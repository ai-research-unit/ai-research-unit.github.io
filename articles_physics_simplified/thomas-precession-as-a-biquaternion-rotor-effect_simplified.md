# __Thomas Precession as a Biquaternion Rotor Effect (simplified)__

----> <a href="../articles_physics/thomas-precession-as-a-biquaternion-rotor-effect.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Thomas precession is a rotor effect: the lab-to-rest transformation is a Hermitian unit-norm biquaternion $\tilde U_{\vec v}=\cosh\frac{\theta_{\mathrm{rpd}}}{2}+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u_v$, the composition of two non-collinear boosts is not a boost but carries a Wigner rotation, and the precession $\vec\omega_T=\frac{1}{c^{2}}\frac{\gamma^{2}}{\gamma+1}\vec a\times\vec v$ is that rotation's continuous limit — one function evaluated at two separations.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$ and $\vec e_\imath^{2}=-e_t$; $\mathbb{B}_\Psi$ the boost sector, $\mathbb{B}_H$ the rotation sector; $\tilde U_{\vec v}$ the lab-to-rest rotor, $\theta_{\mathrm{rpd}}$ the rapidity with $\tanh\theta_{\mathrm{rpd}}=v/c$ and $\vec u_v=\vec v/v$; $\tilde V_\Phi=\gamma(ice_t+\vec v)$ the four-velocity, $\gamma=1/\sqrt{1-\vec v^{2}/c^{2}}$; $\theta_{\mathrm{wgn}}$ the Wigner angle; $\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\tilde U_{\vec v}^{\natural}$ the interval rotor with $d\vec v=\vec a\,dr_t'/c$; $\vec a$ the laboratory acceleration, $\vec a_\perp$ its part perpendicular to $\vec v$; $r_t'=ct'$ the material length; $\vec\omega_T$ the precession's angular velocity; $\vec u_\omega$ its axis; $\tilde u_T$ the Thomas rotor; $g$ the gyromagnetic factor, $\vec S$ the spin, $\vec\mu$ the magnetic moment; $R$ the circular radius, $\Omega$ the orbital angular velocity.

## The Load-Bearing Ideas

### 1. A single boost carries no rotation

The boost rotor is $\tilde U_{\vec v_b}=\cosh\frac{\theta_{\mathrm{rpd},b}}{2}+i\sinh\frac{\theta_{\mathrm{rpd},b}}{2}\vec u$ with $\tanh\theta_{\mathrm{rpd},b}=v_b/c$ and $\vec u=\vec v_b/v_b$; it is Hermitian, lies in $\mathbb{B}_\Psi$, has unit norm $\tilde U_{\vec v_b}\tilde U_{\vec v_b}^{\natural}=e_t$, and acts by rotor conjugation $\tilde Q_2=\tilde U_{\vec v_b}\tilde Q\tilde U_{\vec v_b}^{*}$, which preserves the material sector. For a four-velocity it is the positive Hermitian square root $\tilde U_{\vec v}=\sqrt{-\frac{i}{c}\tilde V_\Phi^{\natural}}$ with $\tilde U_{\vec v}\tilde V_\Phi\tilde U_{\vec v}^{*}=ice_t$: the laboratory-to-rest rotor, fixed by the four-velocity uniquely only up to sign, with the rest frame's orientation left free.

### 2. The composition of two boosts is not a boost

For two boost rotors $\tilde U_{\mathrm{lor},k}=\cosh\frac{\theta_{\mathrm{rpd},k}}{2}+i\sinh\frac{\theta_{\mathrm{rpd},k}}{2}\vec u_\Phi$, the product is unit-norm and admits the polar decomposition $\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}=\tilde U_{\Psi,\mathrm{b}}\tilde u$ with $\tilde U_{\Psi,\mathrm{b}}$ a pure boost and $\tilde u$ a rotation. The product is Hermitian, hence a pure boost with no rotation, if and only if the two directions are parallel or antiparallel; otherwise the real vector part $\vec q=s_1s_2\,\vec u_x\times\vec u_y$ is non-zero. For equal rapidities whose directions make an angle $\theta$, $\tan\frac{\theta_{\mathrm{wgn}}}{2}=\frac{\sinh^{2}\frac{\theta_{\mathrm{rpd}}}{2}\sin\theta}{\cosh^{2}\frac{\theta_{\mathrm{rpd}}}{2}+\sinh^{2}\frac{\theta_{\mathrm{rpd}}}{2}\cos\theta}$, about the normal to the plane of the two boost directions. The rotation factor is a compact-group element, an element of the same $SU(2)$ that carries the topology of the cover, while the boost part is contractible — which is why a closed boost path can return a rotation. Numerically, at equal rapidity $\theta_{\mathrm{rpd}}=1.0$ and angle $\theta=0.7$ the polar decomposition gives $\theta_{\mathrm{wgn}}=0.235423658$, equal to the formula to the printed digits.

### 3. The interval rotor, and the precession as its limit

The rest frame at $t'+dr_t'/c$ is reached from that at $t'$ by $\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\tilde U_{\vec v}^{-1}=\tilde U_{\vec v+d\vec v}\tilde U_{\vec v}^{\natural}$ with $d\vec v=\vec a\,dr_t'/c$, since conjugating by $\tilde U_{\vec v+d\vec v}$ carries the components at $t'$ to those at $t'+dr_t'/c$; it is unit-norm and its polar decomposition $\tilde U_{\mathrm{int}}=\tilde U_{\Psi,\mathrm{b}}\tilde u$ separates the change of speed from the rotation of the rest frame's spatial triad. The rotation factor is the Thomas–Wigner rotation of the interval; the worldline supplies a lab-to-rest rotor event by event, the product of two contains a rotation, and the rotation is the holonomy. In the limit $dr_t'\to0$, with $\delta=\frac{\lvert\vec a_\perp\rvert}{v}\frac{dr_t'}{c}+O(dr_t'^{2}/c^{2})$, $\vec a_\perp=\vec a-\frac{\vec a\cdot\vec v}{v^{2}}\vec v$, $d\theta_{\mathrm{rpd}}=\gamma^{2}(\vec a\cdot\vec u_v)dr_t'/c^{2}$, and the $d\theta_{\mathrm{rpd}}$ terms cancelling between the two products in the denominator, $\tan\frac{\theta_W}{2}=\sinh^{2}\frac{\theta_{\mathrm{rpd}}}{2}\delta+O(dr_t'^{2}/c^{2})$ gives $\theta_W=(\gamma-1)\frac{\lvert\vec a_\perp\rvert}{v}\frac{dr_t'}{c}+O(dr_t'^{2}/c^{2})$. Hence $\omega_T=c\frac{d\theta_W}{dr_t'}=(\gamma-1)\frac{\lvert\vec a_\perp\rvert}{v}=\frac{\gamma-1}{v^{2}}\lvert\vec a\times\vec v\rvert$ with $\frac{\gamma-1}{v^{2}}=\frac{\gamma^{2}}{c^{2}(\gamma+1)}$, and restoring the vector character along $\vec u_{\vec a\times\vec v}$ gives $\vec\omega_T=\frac{1}{c^{2}}\frac{\gamma^{2}}{\gamma+1}\vec a\times\vec v$. The Thomas half is the small-velocity value: $\gamma^{2}/(\gamma+1)\to\frac12$, so $\vec\omega_T\approx\frac{1}{2c^{2}}\vec a\times\vec v$ for $v\ll c$; the $\frac12$ is not inserted by hand but is that limit, arising through the cancellation above. Only the transverse acceleration precesses: since $\vec a\times\vec v=\vec a_\perp\times\vec v$, a purely longitudinal acceleration gives $\vec\omega_T=0$, changing the rapidity but not the velocity's direction.

### 4. One angle at two separations, with the numbers

The finite angle is a function of a pair of boosts, $\theta_W(\vec u_1,\vec u_2)$, and $\vec\omega_T=\frac{c}{dr_t'}\theta_W(\vec u_{\vec v},\vec u_{\vec v+d\vec v})|_{d\vec v\to0}$: nothing is added between the two.

| $dr_t'$ | $\theta_W/dr_t'$ | $\omega_T$ | error |
| --- | --- | --- | --- |
| $10^{-2}$ | $0.743435468664$ | $0.743377298909$ | $5.8\times10^{-5}$ |
| $10^{-3}$ | $0.743377882691$ | $0.743377298909$ | $5.8\times10^{-7}$ |
| $10^{-4}$ | $0.743377339606$ | $0.743377298909$ | $4.1\times10^{-8}$ |

The error falls by two orders per decade, so the finite angle is the rate times the step plus a term of second order; over five triples $(\vec v,\vec a,dr_t')$ the rotation angle equals $(\gamma-1)\lvert\vec a_\perp\rvert dr_t'/v$ with ratio $1.000000$ in each case. The integral relation follows from the composition: successive interval rotors multiply, so the accumulated rotation is the product of their rotation factors.

| steps | $\sum\theta_W$ | $2\pi(\gamma-1)$ | error |
| --- | --- | --- | --- |
| $200$ | $4.187259509$ | $4.188790205$ | $1.5\times10^{-3}$ |
| $2000$ | $4.188774893$ | $4.188790205$ | $1.5\times10^{-5}$ |
| $20000$ | $4.188790016$ | $4.188790205$ | $1.9\times10^{-7}$ |

The accumulated angle is the integral of the rate and the limits are the same number; the error falls by two orders per decade, so the discrepancy is discretisation and not a second effect. The axis is one object too: at $dr_t'=0.5$, $0.1$ and $10^{-3}$ the interval rotor's axis is the normal to the plane of $\vec v$ and $\vec a$. What this settles is that Thomas precession is not a second relativistic effect: it needs no second derivation, no additional postulate and no new physical input — it is the derivative of the Wigner angle along the worldline, and the Thomas half is that derivative's small-velocity value, not an independent coefficient.

### 5. The Thomas rotor and the circular case

The precession can be written as a rotor conjugation in the series' half-angle form: with $\vec u_\omega=\vec u_{\vec a\times\vec v}$ and accumulated angle $\theta_T$, $\frac{d\vec r}{dr_t'}=\frac{1}{c}\vec\omega_T\times\vec r$ for $\vec r\in\mathbb{B}_H$, whose constant-$\vec\omega_T$ solution is $\vec r(r_t')=\tilde u_T(r_t')\vec r(0)\tilde u_T(r_t')^{*}$ with $\tilde u_T=\exp(\frac{\theta_T}{2}\vec u_{\omega,\imath}\vec e_\imath)$, a unit real quaternion; the frame turns through $\theta_T$ while the rotor turns through half that angle, the double-cover half-angle, with $\frac{d\vec r}{dr_t'}=\frac{1}{2c}[\vec r,\vec\omega_T]$ and $\vec\omega_T=-\omega_{T,\imath}\vec e_\imath$. For uniform circular motion, $\vec v=\vec\Omega\times\vec r$, $\vec a=-\Omega^{2}\vec r$, $\lvert\vec r\rvert=R$, $\vec a\cdot\vec v=0$, so $\vec a\times\vec v=-\Omega v^{2}\vec e_z$ and $\vec\omega_T=\frac{\gamma^{2}}{\gamma+1}(-\Omega\frac{v^{2}}{c^{2}})\vec e_z=-(\gamma-1)\Omega\vec e_z$: retrograde. Over one orbit, $T=2\pi/\Omega$, the frame turns $\delta\theta_T=-(\gamma-1)\Omega T=-2\pi(\gamma-1)$, i.e. $-(\gamma-1)$ of a full turn, and non-relativistically $-v^{2}/2c^{2}$ of the orbit.

### 6. The spin, and what the rotor supplies

The Thomas precession is kinematic for any accelerated worldline; its physical importance is that a spin-$\frac12$ particle carries an intrinsic magnetic moment tied to an intrinsic angular momentum, and the general equation containing all of it is the Bargmann–Michel–Telegdi equation. The factor $\frac12$ in the hydrogen spin–orbit coupling is the standard consequence. What the algebra supplies: the boost rotor as a Hermitian unit-norm biquaternion with a single boost containing no rotation; the unique polar decomposition of a product into a pure boost and a $\mathbb{B}_H$ rotation; the exact Wigner angle and axis from the quaternion product with $\vec e_\imath\vec e_\jmath=\epsilon_{\imath\jmath k}\vec e_\imath$ and $\vec e_\imath^{2}=-e_t$, without matrix or tensor apparatus; the interval rotor and its rotation factor; and the half-angle rotor $\tilde u_T$ with its double-valued sign. Standard kinematics transcribed: the rate, its non-relativistic limit and the retrograde circular result; the spin–orbit factor and the anomalous moment; the polar decomposition of $SL(2,\mathbb{C})$, the contraction onto $SU(2)$ and the fibration over hyperbolic three-space. The interpretation: Thomas precession is the holonomy of the boost path — the boost manifold is contractible, but the composition is obstructed by a rotation, and the continuous accumulation of that obstruction is the precession.

## What the Article Does Not Claim

It is kinematic throughout: it relates two functions of one pair of boost vectors and says nothing about the coupling of spin to the rotation, which is a separate import. It does not claim the standard results as new — the rate, the Thomas half, the retrograde orbit, the spin–orbit factor and the $SL(2,\mathbb{C})$ structure are transcribed. The Wigner rotation as an information-theoretic object belongs to the sibling quantum series, not here. It does not claim a derivation of $g=2$, and empirical content is standard kinematics — the framework's claim is structural, so any deviation would have to appear as a modification of the boost composition or of the spin coupling.

## Five-Sentence Summary

1. A single boost is a Hermitian unit-norm biquaternion and contains no rotation.
2. The product of two non-collinear boosts is unit-norm with a polar decomposition into a boost and a Wigner rotation, whose exact angle is the boxed formula.
3. The interval rotor between neighbouring rest frames carries that rotation, and its continuous limit is $\vec\omega_T=\frac{1}{c^{2}}\frac{\gamma^{2}}{\gamma+1}\vec a\times\vec v$.
4. The finite angle and the rate are one function at two separations, confirmed by the tabulated errors falling two orders per decade.
5. The Thomas half is the small-velocity limit, and the whole effect is the holonomy of the boost path.

## One-Sentence Version

Thomas precession is nothing but the rotation factor in the polar decomposition of a product of two boost rotors, accumulated along a worldline — a holonomy of the boost path, with no second relativistic effect required.

## What This Simplification Omits

- The open questions; the notation table and further reading; the detailed matrix-representation check of the interval rotor; the full treatment of the BMT equation and of $g=2$, which belong to companions.

Kept: the claim; the symbol list; the boost rotor and rest-frame construction; the composition law and its exact Wigner angle with the printed numerical value; the interval rotor and the full continuous-limit derivation; the Thomas half and the transverse-only point; both verification tables with every number; the Thomas rotor and half-angle; the circular-motion result and per-orbit advance; the spin and spin–orbit context; what the algebra supplies versus what is transcribed; every non-claim.
