# __Exercise: Boosting a Four-Velocity and Rapidity Composition (simplified)__

----> <a href="../articles_physics/exercise-boosting-a-four-velocity-and-rapidity-composition.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every result in this exercise comes from one operation, rotor conjugation of the four-velocity $\tilde V_\Phi=\gamma(ic\,e_t+\vec v)$ (with $\gamma$ the Lorentz factor) by the boost biquaternion $\tilde U_{\vec v_b}=\cosh\frac{\theta_{\mathrm{rpd},b}}{2}+i\sinh\frac{\theta_{\mathrm{rpd},b}}{2}\vec u_x$ (with $\tanh\theta_{\mathrm{rpd},b}=v_b/c$), and the five problems show what that operation does: it maps four-velocities to four-velocities, subtracts a rapidity in the collinear case, adds rapidities when two boosts are composed, leaves a Thomas–Wigner rotation when they are not collinear, and determines the rotor only up to a rotation of the rest frame.

## The Load-Bearing Ideas

### 1. Boosting a general four-velocity gives the standard parallel–perpendicular transformation

The boost rotor is Hermitian ($\tilde U_{\vec v_b}^{*}=\tilde U_{\vec v_b}$), lies in $\mathbb{B}_\Psi$ (the Hermitian sector) and has unit norm, so the transformation is the two-sided product. Writing $\vec v=\vec v_\parallel+\vec v_\perp$ against the boost direction $\vec{\mathit{Z}}=\vec u_x$ (a real unit pure quaternion with $\vec{\mathit{Z}}^{2}=-e_t$), the result is

$$
\tilde U_{\vec v_b}\tilde V_\Phi\tilde U_{\vec v_b}^{*}=ic\,\gamma_b\gamma\Bigl(1-\frac{\vec v_b\cdot\vec v}{c^{2}}\Bigr)e_t+\gamma\Bigl[\vec v+(\gamma_b-1)\frac{\vec v_b\cdot\vec v}{v_b^{2}}\vec v_b-\gamma_b\vec v_b\Bigr],
$$

with $\gamma_b=(1-v_b^{2}/c^{2})^{-1/2}$. Hence: the result lies in $\mathbb{B}_\Phi$ and keeps its norm, $\langle\tilde V_{\Phi,2}\rangle_{\natural}=\langle\tilde U_{\vec v_b}\rangle_{\natural}\langle\tilde V_\Phi\rangle_{\natural}\langle\tilde U_{\vec v_b}\rangle_{\natural}^{*}=1\cdot(-c^{2})\cdot1=-c^{2}$, so the transformation maps four-velocities to four-velocities — the algebraic content of Lorentz covariance in $\mathbb{B}_\Phi$; its scalar coefficient is $ic\gamma_2$ with $\gamma_2=\gamma_b\gamma(1-\vec v_b\cdot\vec v/c^{2})$, positive for $v_b,v<c$ since $\vec v_b\cdot\vec v\le v_bv<c^{2}$; and the induced velocity is

$$
\vec v_2=\frac{\vec v+(\gamma_b-1)\frac{\vec v_b\cdot\vec v}{v_b^{2}}\vec v_b-\gamma_b\vec v_b}{\gamma_b(1-\vec v_b\cdot\vec v/c^{2})}=\frac{\vec v_\parallel-\vec v_b}{1-\vec v_b\cdot\vec v/c^{2}}+\frac{\vec v_\perp}{\gamma_b(1-\vec v_b\cdot\vec v/c^{2})}.
$$

In the collinear case $\vec v_\perp=0$ this reduces to $v_2=(v-v_b)/(1-v_bv/c^{2})$, i.e. $v_2=c\tanh(\theta_{\mathrm{rpd},v}-\theta_{\mathrm{rpd},b})$: a boost subtracts its rapidity from that of the four-velocity it acts on. This fixes the direction convention used throughout: the rotor carries the lab to the frame moving with $+\vec v_b$, so the particle's speed is reduced by $v_b$.

Numerical instance: with $\vec v=0.6c\,\vec e_x$ and $\vec v_b=0.5c\,\vec e_y$ (orthogonal), $\gamma=1.25$, $\gamma_b=1.1547005$, $\vec v_b\cdot\vec v=0$, $\gamma_2=\gamma_b\gamma=1.4433757$, $\vec v_2=(0.5196152,\,-0.5,\,0)c$ and $\lvert\vec v_2\rvert=0.7211103c$, with the norm preserved at $-1$ in the units of the check: the transverse component is contracted by $1/\gamma_b$ (from $0.6c$ to $0.5196c$) and the boost direction acquires the recoil $-v_b$.

### 2. Collinear boosts multiply, and rapidities add

With $c_i=\cosh\frac{\theta_{\mathrm{rpd},i}}{2}$, $s_i=\sinh\frac{\theta_{\mathrm{rpd},i}}{2}$ and $\vec{\mathit{Z}}=\vec u_y$, the product of the imaginary vector parts is $(i\vec{\mathit{Z}})(i\vec{\mathit{Z}})=i^{2}\vec{\mathit{Z}}^{2}=(-1)(-1)=+e_t$, so two boosts in the same direction multiply hyperbolically:

$$
\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}=\cosh\frac{\theta_{\mathrm{rpd},1}+\theta_{\mathrm{rpd},2}}{2}+i\sinh\frac{\theta_{\mathrm{rpd},1}+\theta_{\mathrm{rpd},2}}{2}\vec u_y .
$$

The product is Hermitian, lies in $\mathbb{B}_\Psi$ and has unit norm, so it is a pure boost: boosts in a common direction form a one-parameter subgroup and their rapidities add. The velocity it represents is $w=c\tanh(\theta_{\mathrm{rpd},1}+\theta_{\mathrm{rpd},2})$, giving the velocity-addition formula

$$
w=\frac{v_{b_1}+v_{b_2}}{1+v_{b_1}v_{b_2}/c^{2}} :
$$

for $v_{b_1}=0.5c$ and $v_{b_2}=0.6c$ this is $w=1.1c/1.3=0.8461538c$, which is $\tanh(\operatorname{atanh}0.5+\operatorname{atanh}0.6)$ to machine precision.

There is no contradiction with Problem 1: the product is the composition of two *coordinate changes*, while Problem 1 is the action of a *single* coordinate change on a four-velocity, which subtracts the frame rapidity. The two statements are the multiplication and the action of the same group, and in the collinear case the action's rapidity shift is the group's rapidity sum with a sign.

### 3. Non-collinear boosts leave a Thomas–Wigner rotation

Using $\vec{\mathit{Z}}_2\vec{\mathit{Z}}_1=-\vec{\mathit{Z}}_2\cdot\vec{\mathit{Z}}_1+\vec{\mathit{Z}}_2\times\vec{\mathit{Z}}_1$ for unit pure quaternions, so $(i\vec{\mathit{Z}}_2)(i\vec{\mathit{Z}}_1)=-\vec{\mathit{Z}}_2\vec{\mathit{Z}}_1=\cos\theta_{\mathrm{btw}}+\vec{\mathit{Z}}_1\times\vec{\mathit{Z}}_2$ (with $\theta_{\mathrm{btw}}$ the angle between the two boost directions), the product is

$$
P=\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}=\underbrace{(c_1c_2+s_1s_2\cos\theta_{\mathrm{btw}})}_{a}+\underbrace{s_1s_2\,\vec u_y\times\vec u_z}_{\vec q}+i\underbrace{(c_2s_1\vec u_y+c_1s_2\vec u_z)}_{\vec w},
$$

with $a$ a real scalar, $\vec q$ a real vector of magnitude $s_1s_2\sin\theta_{\mathrm{btw}}$ orthogonal to $\vec w$, and $i\vec w$ an imaginary vector. $P$ is Hermitian exactly when its real vector part vanishes, i.e. when $s_1s_2\sin\theta_{\mathrm{btw}}=0$: for nonzero rapidities, a product of two boosts is a pure boost only when the directions are parallel or antiparallel. Otherwise it is a boost together with a rotation and has left $\mathbb{B}_\Psi$. Its norm is $\langle P\rangle_{\natural}=a^{2}+\lvert\vec q\rvert^{2}-\lvert\vec w\rvert^{2}=1$, using $\vec q\cdot\vec w=0$, and its polar decomposition $P=\tilde H_\Psi\tilde u_{\mathrm r}$ has

$$
\cosh\theta_{\mathrm{rpd}}=\cosh\theta_{\mathrm{rpd},1}\cosh\theta_{\mathrm{rpd},2}+\sinh\theta_{\mathrm{rpd},1}\sinh\theta_{\mathrm{rpd},2}\cos\theta_{\mathrm{btw}}
$$

for the total rapidity, and

$$
\tan\frac{\theta_W}{2}=\frac{\lvert\vec q\rvert}{a}=\frac{\sinh\frac{\theta_{\mathrm{rpd},1}}{2}\sinh\frac{\theta_{\mathrm{rpd},2}}{2}\sin\theta_{\mathrm{btw}}}{\cosh\frac{\theta_{\mathrm{rpd},1}}{2}\cosh\frac{\theta_{\mathrm{rpd},2}}{2}+\sinh\frac{\theta_{\mathrm{rpd},1}}{2}\sinh\frac{\theta_{\mathrm{rpd},2}}{2}\cos\theta_{\mathrm{btw}}}
$$

for the Thomas–Wigner angle, with $0\le\theta_W<\pi$ since the numerator is non-negative and $a\ge\cosh\frac{\theta_{\mathrm{rpd},1}-\theta_{\mathrm{rpd},2}}{2}>0$; the rotation axis is the normal to the plane of the two boost directions, $\vec u_{\mathrm r}=\vec u_{\vec v_{b_2}\times\vec v_{b_3}}$, the direction of $\vec q$.

The rotation is intrinsic, but the split of $P$ into boost and rotation is canonical only in this right-polar sense: the left-polar form $P=\tilde u_{\mathrm r}\tilde H_{\Psi,2}$ with $\tilde H_{\Psi,2}=\tilde u_{\mathrm r}^{-1}\tilde H_\Psi\tilde u_{\mathrm r}$ is equally valid, with the same rapidity and a different boost axis, so only $\theta_{\mathrm{rpd}}$ and $\theta_W$ are convention-independent.

Special case, equal orthogonal rapidities: with $\theta_{\mathrm{rpd},1}=\theta_{\mathrm{rpd},2}=\theta_{\mathrm{rpd}}$ and $\theta_{\mathrm{btw}}=\pi/2$, $\cosh\theta_{\mathrm{rpd}}=\cosh^{2}\theta_{\mathrm{rpd}}$ and $a=\cosh^{2}\frac{\theta_{\mathrm{rpd}}}{2}$, so $\tan\frac{\theta_W}{2}=\tanh^{2}\frac{\theta_{\mathrm{rpd}}}{2}$ exactly — checked numerically for $\theta_{\mathrm{rpd}}=0.5,1,1.5,2,3$ to $10^{-12}$.

Numerical instance: with $\theta_{\mathrm{rpd},1}=\theta_{\mathrm{rpd},2}=\operatorname{atanh}0.6=0.6931472$ along $\vec u_y=\vec u_{e,1}$ and $\vec u_z=\vec u_{e,2}$ (each boost $0.6c$), $P=1.125+0.375\,i\vec e_x+0.375\,i\vec e_y+0.125\,\vec e_z$ — not Hermitian, the real $\vec e_z$ term $s_1s_2=0.125$ being the antisymmetric part; $\theta_{\mathrm{rpd}}=1.0163481$ with composed speed $c\tanh\theta_{\mathrm{rpd}}=0.7683749c$, the same as applying the velocity addition twice; $\theta_W=12.68038^{\circ}=0.2213144$ rad with $\tilde u_{\mathrm r}=0.9938837+0.1104315\,\vec u_{e,3}$. The frame reached by $P$ has lab four-velocity $ic\,P^{-1}(P^{-1})^{*}=1.5625i\,e_t+0.9375\,\vec e_x+0.75\,\vec e_y$, i.e. velocity $(0.6,0.48,0)c$ — magnitude $0.7683749c$ at $38.66^{\circ}$ from $\vec u_{e,1}$ — while the boost part $\tilde H_\Psi$ has axis $\vec u_4=(0.6246950,0.7808688,0)$ at $51.34^{\circ}$, the velocity direction rotated by the Wigner angle. The two orderings do not agree: $\tilde U_{\Psi,\mathrm b,1}\tilde U_{\Psi,\mathrm b,2}$ is a different rotor, with the opposite sense of Wigner rotation, so the two boost directions do not merely "add".

### 4. The square-root relation gives the lab-to-rest rotor

The companion's relation $\tilde U_{\Psi,\mathrm b}=\sqrt{-\frac{i}{c}\tilde V_\Phi^{\natural}}$, with the branch $\mathrm{Sc}(\tilde U_{\Psi,\mathrm b})>0$, is correct: with $\tilde V_\Phi^{\natural}=\gamma(ic\,e_t-\vec v)$,

$$
-\frac{i}{c}\tilde V_\Phi^{\natural}=\gamma\,e_t+i\gamma\frac{\vec v}{c}=\cosh\theta_{\mathrm{rpd}}+i\sinh\theta_{\mathrm{rpd}}\,\vec u_6=\exp\bigl(\theta_{\mathrm{rpd}}\,i\vec u_6\bigr),
$$

hyperbolic because $(i\vec u_6)^{2}=(-1)(-1)=+e_t$, whose positive Hermitian square root is exactly the boost biquaternion of rapidity $\theta_{\mathrm{rpd}}=\operatorname{atanh}(v/c)$. The element has eigenvalues $\exp(\pm\theta_{\mathrm{rpd}})>0$, so its two square roots are $\pm\tilde U_{\Psi,\mathrm b}$ and the branch selects one; the quaternion conjugate $\tilde U_{\Psi,\mathrm b}^{\natural}$ (the boost of rapidity $-\theta_{\mathrm{rpd}}$) is *not* a square root — it squares to $\cosh\theta_{\mathrm{rpd}}-i\sinh\theta_{\mathrm{rpd}}\vec u_6$. And $\tilde U_{\Psi,\mathrm b}\tilde V_\Phi\tilde U_{\Psi,\mathrm b}^{*}=ic\,e_t$: the rotor (14) carries the lab to the particle's rest frame. Applied the other way, $\tilde U_{\Psi,\mathrm b}(ic\,e_t)\tilde U_{\Psi,\mathrm b}^{*}=ic\cosh\theta_{\mathrm{rpd}}e_t-c\sinh\theta_{\mathrm{rpd}}\vec u_6$ has induced velocity $-\vec v$; the rotor carrying rest to $\tilde V_\Phi$ is the conjugate $\tilde U_{\Psi,\mathrm b}^{\natural}$, giving $+\vec v$. So the sign is fixed entirely by the conjugate inside the formula, and a reader who takes "the boost associated with $\tilde V_\Phi$" to be the rotor that *produces* $\tilde V_\Phi$ will use $\tilde U_{\Psi,\mathrm b}$ where $\tilde U_{\Psi,\mathrm b}^{\natural}$ is required and obtain $-\vec v$: the formula is correct but the parent does not state its direction.

What the relation determines is the *Hermitian* (pure-boost) rotor, and no more: if $P$ is any unit-norm rotor with $P\tilde V_\Phi P^{\dagger}=ic\,e_t$, then $\tilde U_{\Psi,\mathrm b}P$ is another for every spatial rotation $\tilde u_{\mathrm r}\in SU(2)$, since $\tilde u_{\mathrm r}(ic\,e_t)\tilde u_{\mathrm r}^{*}=ic\,e_t$. The four-velocity therefore determines the rotor only up to left multiplication by a rotation — it determines the boost and leaves the orientation of the rest frame free, and (14) picks the unique Hermitian representative with positive scalar part. This is why the Thomas–Wigner rotation of Problem 3 is invisible in a single four-velocity but reappears in the composition of two: the four-velocity carries a boost, not a rotation.

### 5. A varying rapidity, and the boundary of the addition law

When the boost parameter is a function $\xi(\tau)$ of a scalar trajectory parameter, the coordinate velocity is

$$
\beta(\tau)=\frac{\tanh\xi+\tau\frac{d\xi}{d\tau}}{1+\tau\frac{d\xi}{d\tau}\tanh\xi},
$$

the same rational form as the addition law with $\tau\frac{d\xi}{d\tau}$ in place of $\tanh\theta_{\mathrm{rpd},2}$; whenever $\lvert\tau\frac{d\xi}{d\tau}\rvert<1$ it is exactly $\tanh(\xi+\operatorname{atanh}(\tau\frac{d\xi}{d\tau}))$ and $\beta<1$ holds, while for $\lvert\tau\frac{d\xi}{d\tau}\rvert>1$ no real rapidity has that tangent and $\beta$ can pass through $1$. The interval identity

$$
c^{2}d{r'_{t}}^{2}-dx_1^{2}=c^{2}d\tau_b^{2}\Bigl(1-\bigl(\tau\tfrac{d\xi}{d\tau}\bigr)^{2}\Bigr)
$$

shows the worldline is timelike exactly while $\lvert\tau\frac{d\xi}{d\tau}\rvert<1$ and spacelike beyond, the value $1$ being where it crosses the cone. For the linear profile $\xi=\alpha\tau$,

$$
\beta=\frac{\tanh\alpha\tau+\alpha\tau}{1+\alpha\tau\tanh\alpha\tau},
$$

which equals $1$ exactly at $\alpha\tau=1$, exceeds $1$ for $\alpha\tau>1$, reaches its maximum $\beta=1.02049$ at $\alpha\tau=\sqrt{2}$, and decays back towards $1$ from above as $\alpha\tau\to\infty$.

This does not contradict Problem 2 and does not open the light cone: Problem 2 composes *fixed* rapidities, that is inertial frames, while the rotor here is a different rotor at every $\tau$, which is not a coordinate change to another inertial frame. What the interval identity identifies is that the worldline itself leaves the timelike region, so past that point it is not the worldline of a material corpuscle.

## What the Exercise Does Not Claim

- No new formalism is introduced: every result follows from the boost biquaternion and rotor conjugation defined in the two parent articles.
- No claim that a product of two boosts is a boost: for non-collinear directions it is a boost times a rotation, and only $\theta_{\mathrm{rpd}}$ and $\theta_W$ are convention-independent.
- No claim that the four-velocity determines a rotation: it determines the boost and leaves the rest-frame orientation free.
- No claim that a varying rapidity violates causality: the composite is not a coordinate change between inertial frames, and past $\lvert\tau\frac{d\xi}{d\tau}\rvert=1$ the worldline is simply no longer timelike.
- The parent's formula is not wrong: it is correct on every case computed here, including non-collinear directions; the gap is only in the statement of its direction, and its own displayed application is in the consistent direction.

## Numbers Kept from the Original

Orthogonal instance: $\gamma=1.25$, $\gamma_b=1.1547005$, $\gamma_2=1.4433757$, $\vec v_2=(0.5196152,\,-0.5,\,0)c$, $\lvert\vec v_2\rvert=0.7211103c$, norm $-1$ in the units of the check. Collinear instance: $w=1.1c/1.3=0.8461538c$ for $0.5c$ and $0.6c$. Wigner special case: $\tan\frac{\theta_W}{2}=\tanh^{2}\frac{\theta_{\mathrm{rpd}}}{2}$ verified for $\theta_{\mathrm{rpd}}=0.5,1,1.5,2,3$ to $10^{-12}$. Wigner instance: $P=1.125+0.375\,i\vec e_x+0.375\,i\vec e_y+0.125\,\vec e_z$, $s_1s_2=0.125$, $\theta_{\mathrm{rpd},i}=\operatorname{atanh}0.6=0.6931472$, total $\theta_{\mathrm{rpd}}=1.0163481$, speed $0.7683749c$, $\theta_W=12.68038^{\circ}=0.2213144$ rad, $\tilde u_{\mathrm r}=0.9938837+0.1104315\,\vec u_{e,3}$, four-velocity $1.5625i\,e_t+0.9375\,\vec e_x+0.75\,\vec e_y$ with velocity $(0.6,0.48,0)c$ at $38.66^{\circ}$, boost axis $\vec u_4=(0.6246950,0.7808688,0)$ at $51.34^{\circ}$. Varying rapidity: $\beta=1.02049$ at $\alpha\tau=\sqrt{2}$, with $\beta(1.4)=1.0204776$, $\beta(1.5)=1.0201151$, $\beta(2)=1.0122854$ — the source's printed table reproduced to seven decimals, sampled at $1.4$ while the exact maximum sits at $\sqrt{2}$.

## Five-Sentence Summary

1. Rotor conjugation of a general four-velocity by a Hermitian unit-norm boost rotor returns a four-velocity with norm $-c^{2}$, scalar coefficient $ic\gamma_b\gamma(1-\vec v_b\cdot\vec v/c^{2})$ and the standard parallel–perpendicular velocity, which in the collinear case is the rapidity subtraction $v_2=(v-v_b)/(1-v_bv/c^{2})$.
2. Two collinear boosts multiply to a pure boost of summed rapidity, giving $w=(v_{b_1}+v_{b_2})/(1+v_{b_1}v_{b_2}/c^{2})$, consistent with the subtraction of Problem 1 because multiplication and action are different operations of the same group.
3. Two non-collinear boosts give $P=a+\vec q+i\vec w$, Hermitian only for parallel or antiparallel directions, and otherwise a boost times a rotation with total rapidity $\cosh\theta_{\mathrm{rpd}}=\cosh\theta_{\mathrm{rpd},1}\cosh\theta_{\mathrm{rpd},2}+\sinh\theta_{\mathrm{rpd},1}\sinh\theta_{\mathrm{rpd},2}\cos\theta_{\mathrm{btw}}$ and Wigner angle $\tan\frac{\theta_W}{2}=\lvert\vec q\rvert/a$ about the normal to the boost plane.
4. The square-root relation $\tilde U_{\Psi,\mathrm b}=\sqrt{-\frac{i}{c}\tilde V_\Phi^{\natural}}$ is verified and is the lab-to-rest rotor, so the rest-to-lab rotor is its conjugate and the sign error of using the wrong one gives $-\vec v$; the four-velocity fixes a boost and leaves a rest-frame rotation free.
5. A varying rapidity reproduces the addition law's rational form with $\tau\frac{d\xi}{d\tau}$ as the second rapidity, the worldline is timelike exactly while $\lvert\tau\frac{d\xi}{d\tau}\rvert<1$, and for $\xi=\alpha\tau$ the velocity peaks at $1.02049$ at $\alpha\tau=\sqrt{2}$ — not a counterexample to rapidity addition.

## One-Sentence Version

Boosting a four-velocity, composing boosts and taking the square root of a four-velocity are one operation seen three ways, and each returns the standard relativistic result with the direction conventions made explicit.

## What This Simplification Omits

- The introduction's account of the assumed conventions, the step-by-step algebra expanding $\tilde U_{\Psi,\mathrm b}\tilde V_\Phi$ term by term, the derivation of the polar decomposition via $\mathrm{Sc}(\tilde u_{\mathrm r})=a/\cosh\frac{\theta_{\mathrm{rpd}}}{2}$, the six further problems left to the reader, the Summary of Notation and Further Reading.

Kept: the boost rotor with its Hermiticity, sector, unit norm and rapidity; the result of Problem 1 with all four parts and the positivity argument; the collinear reduction and the direction convention; the orthogonal numerical instance in full; the collinear product with $(i\vec{\mathit{Z}})^{2}=+e_t$, rapidity addition, the velocity-addition formula and its arithmetic; the reconciliation of addition and subtraction; the non-collinear product with $a$, $\vec q$, $\vec w$, the Hermiticity condition, the norm $a^{2}+\lvert\vec q\rvert^{2}-\lvert\vec w\rvert^{2}=1$, the total rapidity, the Wigner angle and its bounds, the axis, the left-polar caveat, the equal-orthogonal special case with its $10^{-12}$ check and the full numerical instance; the square-root relation with its exponential form, eigenvalues, branch, the non-root conjugate, both conjugation directions and the sign error; the residual-rotation statement and the boost-not-rotation conclusion; the varying rapidity with the rational form, the interval identity, the $\alpha\tau=1$ crossing, the peak at $1.02049$ and the table values; and the five disclaimers with the note that the parent's formula is correct while its direction is unstated.
