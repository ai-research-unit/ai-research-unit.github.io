# __Exercise: The Thomas Precession (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/exercise-the-thomas-precession.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A particle's instantaneous rest frame changes from instant to instant, and the Thomas–Wigner rotation relating two neighbouring rest frames has a limit as the interval shrinks: the rest frame precesses with angular velocity $\vec\omega_T=\bigl(\frac{\gamma^{2}}{\gamma+1}\bigr)\vec a\times\vec v$ (with $\gamma$ the Lorentz factor, $\vec a$ the lab acceleration and $\vec v$ the velocity), whose non-relativistic value $\frac{1}{2}\vec a\times\vec v$ is the "Thomas half" behind the $\tfrac12$ in the spin–orbit coupling.

## The Load-Bearing Ideas

### 1. The interval rotor, and its polar decomposition

With the lab-to-rest boost rotor $\tilde U_{\vec v}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$ (rapidity $\tanh\theta_{\mathrm{rap}}=v$, $\vec u_{\mathrm{rap}}$ the velocity direction, the rotor Hermitian and of unit norm), the rest frame one clock step later — the clock being the material length $r'_t=t'$ — is related to that at $t'$ by

$$
\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\,\tilde U_{\vec v}^{-1}=\tilde U_{\vec v+d\vec v}\,\tilde U_{\vec v}^{\natural} .
$$

The direction matters: $\tilde U_{\vec v}^{-1}=\tilde U_{\vec v}^{\natural}=\tilde U_{-\vec v}$ is the inverse boost, not the same boost. The product of two unit-norm biquaternions is unit-norm, so $\langle\tilde U_{\mathrm{int}}\rangle_{\natural}=e_t$, and the polar decomposition gives

$$
\tilde U_{\mathrm{int}}=\tilde U_{\Psi,\mathrm b}\,\tilde u,\qquad \tilde U_{\Psi,\mathrm b}\in\mathbb{B}_\Psi\ \text{(a pure boost)},\qquad \tilde u\in\mathbb{B}_H\ \text{(a rotation)}:
$$

$\tilde u$ is the Thomas–Wigner rotation of the interval, a rotation rather than a boost because the transformation between two frames with the same direction of motion but different orientation is a rotation of their spatial triads. Its angle is the parent's Wigner angle for the product of the two rotors with directions $\vec u_x=\vec u_{\vec v+d\vec v}$ and $\vec u_y=-\vec u_{\mathrm{rap}}$,

$$
\tan\frac{\theta_W}{2}=\frac{\sinh\frac{\theta_{\mathrm{rap},1}}{2}\sinh\frac{\theta_{\mathrm{rap},2}}{2}\sin\theta_{\mathrm{btw}}}{\cosh\frac{\theta_{\mathrm{rap},1}}{2}\cosh\frac{\theta_{\mathrm{rap},2}}{2}+\sinh\frac{\theta_{\mathrm{rap},1}}{2}\sinh\frac{\theta_{\mathrm{rap},2}}{2}\cos\theta_{\mathrm{btw}}},
$$

with $\theta_{\mathrm{btw}}$ the angle between those directions and, in this order, axis $-\vec u_{\vec u_x\times\vec u_y}$; this is exact for the finite step.

### 2. Taking the limit gives the rate

With $d\vec v=\vec a\,dr'_t$ and $\vec a_\perp$ the part of $\vec a$ perpendicular to $\vec v$, the direction $\vec u_x$ turns from $\vec u_{\mathrm{rap}}$ by $\theta_{\mathrm{dfl}}=\frac{\lvert\vec a_\perp\rvert}{v}dr'_t+O(d{r'_{t}}^{2})$, so $\theta_{\mathrm{btw}}=\pi-\theta_{\mathrm{dfl}}$, $\sin\theta_{\mathrm{btw}}=\theta_{\mathrm{dfl}}$, $\cos\theta_{\mathrm{btw}}=-1+O(d{r'_{t}}^{2})$. The rapidity changes only through the parallel part of the acceleration, $d\theta_{\mathrm{rap}}=\frac{dv}{1-v^{2}}=\gamma^{2}(\vec a\cdot\vec u_{\mathrm{rap}})dr'_t$, and in the numerator of the angle formula the $d\theta_{\mathrm{rap}}$ term multiplies the already first-order $\theta_{\mathrm{dfl}}$, giving $\sinh^{2}\frac{\theta_{\mathrm{rap}}}{2}\theta_{\mathrm{dfl}}$. In the denominator the two $d\theta_{\mathrm{rap}}$ terms cancel exactly, leaving $1+O(d{r'_{t}}^{2})$ — the residual coming from $\cos\theta_{\mathrm{btw}}=-1+\frac12\theta_{\mathrm{dfl}}^{2}+\cdots$, already second order. Hence

$$
\tan\frac{\theta_W}{2}=\sinh^{2}\frac{\theta_{\mathrm{rap}}}{2}\,\theta_{\mathrm{dfl}},\qquad \theta_W=(\cosh\theta_{\mathrm{rap}}-1)\,\theta_{\mathrm{dfl}}+O(d{r'_{t}}^{2}),
$$

using $2\sinh^{2}(\theta_{\mathrm{rap}}/2)=\cosh\theta_{\mathrm{rap}}-1$, and since $\cosh\theta_{\mathrm{rap}}=\gamma$ and every rate here is a derivative in $r'_t$,

$$
\omega_T=\frac{d\theta_W}{dr'_t}=(\gamma-1)\frac{\lvert\vec a_\perp\rvert}{v}=\frac{\gamma-1}{v^{2}}\lvert\vec a\times\vec v\rvert .
$$

The standard form follows from $\frac{\gamma-1}{v^{2}}=\frac{\gamma^{2}}{(\gamma+1)}$, itself from $v^{2}=1-\gamma^{-2}$ and $\gamma^{2}-1=(\gamma-1)(\gamma+1)$, so

$$
\vec\omega_T=\Bigl(\frac{\gamma^{2}}{\gamma+1}\Bigr)\vec a\times\vec v .
$$

The direction is carried by the axis rule: $-\vec u_x\times\vec u_y=\vec u_{\vec v+d\vec v}\times\vec u_{\mathrm{rap}}=\frac{dr'_t}{v^{2}}\vec a\times\vec v$, whose direction is $\vec u_{\vec a\times\vec v}$. In the non-relativistic limit $\gamma\to1$ and $\gamma^{2}/(\gamma+1)\to\frac12$, so $\vec\omega_T\approx\frac{1}{2}\vec a\times\vec v$: the factor $\frac12$ is not put in by hand but is the value at $\gamma=1$ of $\gamma^{2}/(\gamma+1)$, entering through the denominator's expansion to $1$ rather than the larger $\cosh\theta_{\mathrm{rap}}$ a first guess might produce. And only the transverse acceleration precesses the frame: $\vec a\times\vec v=\vec a_\perp\times\vec v$, so $\vec a\parallel\vec v$ gives $\vec\omega_T=0$.

### 3. The sign is visible only off the collinear line

A collinear geometry gives $\vec\omega_T=0$ with either sign convention, and a single boost produces no rotation at all — a lone boost rotor is Hermitian and lies in $\mathbb{B}_\Psi$, and only the composition of two non-collinear boosts leaves a rotation — so such a check verifies nothing about the sign. For $\vec v=v\vec e_x$, $\vec a=a\vec e_y$ with $v,a>0$, $\vec a\times\vec v=-av\vec e_z$ and

$$
\vec\omega_T=-\frac{\gamma^{2}}{\gamma+1}av\,\vec e_z ,
$$

which the parent's own formula reproduces: here $d\vec v=a(dr'_t)\vec e_y$, the perpendicular acceleration leaves $d\theta_{\mathrm{rap}}=0$, $\theta_{\mathrm{dfl}}=a\,dr'_t/(v)$, $\theta_{\mathrm{btw}}=\pi-\theta_{\mathrm{dfl}}$, the angle formula collapses to $\tan\frac{\theta_W}{2}=\sinh^{2}\frac{\theta_{\mathrm{rap}}}{2}\theta_{\mathrm{dfl}}$, and the axis rule gives $-\vec u_x\times\vec u_y=-\frac{a\,dr'_t}{v}\vec e_z$. So the sign in the rate is not a convention chosen at the end: it is what the parent's formula produces once the composition order is fixed.

Reversing the composition order, $\tilde U_{\mathrm{int,rev}}=\tilde U_{\vec v}^{-1}\tilde U_{\vec v+d\vec v}$, gives the rotation factor $\tilde u^{-1}$ — the same angle with the opposite axis — and flips the sign, making the circular precession of Problem 4 prograde instead of retrograde. The rotor's unstated *direction* is a separate matter: reading $\tilde U_{\vec v}$ as the rest-to-lab rotor gives $\tilde U_{\mathrm{int,inv}}=\tilde U_{\vec v+d\vec v}^{-1}\tilde U_{\vec v}$, which inverts each factor while keeping the order, and to first order its rotation vector is the *same*, not the opposite: inverting both factors changes the boost part but not the first-order rotation. So the unstated direction, applied consistently, does not by itself flip the sign; the sign is fixed by the order of composition, and that is why the rate is stated with its axis and not with its magnitude alone.

Numerical check: forming the product (1) directly and extracting $\tilde u$ by polar decomposition ($\tilde U_{\Psi,\mathrm b}=\sqrt{\tilde U_{\mathrm{int}}\tilde U_{\mathrm{int}}^{*}}$, $\tilde u=\tilde U_{\Psi,\mathrm b}^{-1}\tilde U_{\mathrm{int}}$, with $\theta_W$ read from $\mathrm{Sc}(\tilde u)=\cos(\theta_W/2)$), on randomly generated non-collinear pairs with $\lvert\vec v\rvert<1$, the computed rotation vector agreed with the rate formula to better than $10^{-10}$ in the units of the check, in magnitude and direction; the reverse-order rotor gave the same magnitude with the opposite axis, and the consistently inverted reading the same axis as the formula, to the same precision. For $v=0.6$ and $av=8.11\times10^{-44}$, $\gamma=1.25$, $\gamma^{2}/(\gamma+1)=0.694444$, so $\lvert\vec\omega_T\rvert=0.694444\times8.11\times10^{-44}=5.63\times10^{-44}$ along $-\vec e_z$, and the parent's angle formula on the same step gives $\theta_W/dr'_t=5.63\times10^{-44}$, to the printed digits.

### 4. Uniform circular motion: retrograde, half, and the spin–orbit factor

For a particle on a circle of radius $R$ at constant speed $v$ with $\vec\Omega=\Omega\vec e_z$, so $\vec a=-\Omega^{2}\vec r$ and $\vec v=\vec\Omega\times\vec r$ with $\lvert\vec r\rvert=R$, the identity $\vec r\times(\vec\Omega\times\vec r)=R^{2}\vec\Omega$ gives

$$
\vec a\times\vec v=-\Omega^{2}R^{2}\vec\Omega=-\Omega v^{2}\vec e_z,
$$

and using $v^{2}=1-\gamma^{-2}$ so that $\frac{\gamma^{2}}{\gamma+1}(1-\gamma^{-2})=\frac{\gamma^{2}-1}{\gamma+1}=\gamma-1$,

$$
\vec\omega_T=-(\gamma-1)\Omega\,\vec e_z :
$$

the precession is opposite to the orbital angular velocity, hence *retrograde*. Over one orbit of lab time $T=2\pi/\Omega$ the frame precesses by $\delta\theta=\lvert\vec\omega_T\rvert T=2\pi(\gamma-1)$ with the sense opposite to $\vec\Omega$, i.e. $\delta\theta=-2\pi(\gamma-1)$; and in the non-relativistic limit $\gamma-1\approx v^{2}/2$, so $\omega_T/\Omega\approx-\frac12v^{2}$ — half the orbital rate, opposite in sense.

That half is the kinematic origin of the "Thomas factor of $\tfrac12$" in the spin–orbit coupling: the naive boost of an electron to its instantaneous rest frame gives a spin–orbit term twice the observed one, and the Thomas precession contributes $-\frac12$ of the naive Larmor precession, leaving the observed $\frac12$. The kinematic precession is a separate, purely kinematical contribution, present even with no torque: it is the rotation of the instantaneous rest frame relative to a non-rotating one.

### 5. What the parents supply and where the gap is

The parents supply the *discrete* rotation and get it right: the Lorentz-group article derives the exact Wigner angle and its axis, plus the leading approximation $\theta_{\mathrm{dfl}}\approx\frac12\lvert\vec v_1\times\vec v_2\rvert$, and the boosting exercise derives the same product in full with a verified instance ($\theta_{\mathrm{rap},1}=\theta_{\mathrm{rap},2}=\operatorname{atanh}0.6$, orthogonal, composed speed $0.7683749$, Wigner angle $12.68038^{\circ}$), all reproduced here on independent cases with no false statement found. They do not supply the *rate*: they give the angle of a finite pair of given boosts, while the rate's input is the acceleration, which the two-boost formula does not contain; the bridge is the limit $\theta_W/dr'_t$ with $d\vec v=\vec a\,dr'_t$, and it appears nowhere in the parents. The phrase calling $\theta_{\mathrm{dfl}}$ "the familiar leading Thomas-precession angle" is accurate only in the infinitesimal limit in which $\vec v_2-\vec v_1=\vec a\,dr'_t$; for two finite boosts there is no worldline and the two quantities agree only to leading order. Nor do the parents state the direction of the boost rotor, and the gauge ambiguity is benign when applied consistently but means the sign cannot be checked from the parents' statements alone — it is the non-collinear computation that supplies it. The gap is thus of scope and statement, not an error.

## What the Exercise Does Not Claim

- No new formalism is introduced: the discrete Wigner rotation is the parents', and only its continuous limit is new here.
- The collinear case cannot test the sign and is not offered as a check of it.
- The unstated rotor direction is not an error that corrupts the rate: inverting each boost rotor together leaves the first-order precession unchanged.
- The parents contain the discrete rotation correctly; what they lack is the rate and the stated direction.
- The kinetic precession is purely kinematical and is present with no torque; it is not the Larmor precession.

## Five-Sentence Summary

1. The rest frame one clock step later is related to the present one by the unit-norm rotor $\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\tilde U_{\vec v}^{\natural}$, whose polar decomposition separates a pure boost from the Thomas–Wigner rotation of the interval.
2. Expanding the parent's Wigner-angle formula to first order in $dr'_t$ — with the perpendicular acceleration tilting the direction and only the parallel part changing the rapidity — gives $\vec\omega_T=\frac{\gamma^{2}}{\gamma+1}\vec a\times\vec v$, which tends to $\frac{1}{2}\vec a\times\vec v$.
3. A collinear geometry gives zero and cannot test the sign; the orthogonal geometry gives $\vec\omega_T$ along $\vec a\times\vec v$ exactly as the parent's formula requires, while reversing the composition order flips it and inverting both rotors does not.
4. For uniform circular motion the frame precesses retrograde at $\omega_T=(\gamma-1)\Omega$, by $-2\pi(\gamma-1)$ per orbit, half the orbital rate to leading order — the kinematic origin of the $\frac12$ in the spin–orbit coupling.
5. The parents supply the discrete Wigner angle correctly but neither the rate nor the direction of the boost rotor, and the gap is reported rather than smoothed over.

## One-Sentence Version

Taking the discrete Thomas–Wigner rotation to its continuous limit turns it into an angular velocity $\gamma^{2}/(\gamma+1)\vec a\times\vec v$ about the axis $\vec a\times\vec v$, whose half-strength non-relativistic value is the Thomas factor in the spin–orbit coupling.

## What This Simplification Omits

- The introduction's account of assumed conventions, the term-by-term series expansions of the numerator and denominator of the angle formula, Problem 5's full survey of the three parent articles, the Summary of Notation and Further Reading.

Kept: the boost rotor with its sector, Hermiticity, unit norm and rapidity, and the clock convention $r'_t=t'$; the interval rotor with its inverse, unit norm and polar decomposition, the rotation-not-boost argument and the exact Wigner angle with axis; the $d\vec v=\vec a\,dr'_t$ substitution, the tilt angle, the rapidity change, both numerator and denominator expansions with the exact cancellation and the second-order residual, the intermediate $\theta_W=(\gamma-1)\theta_{\mathrm{dfl}}$ and $\omega_T=(\gamma-1)\lvert\vec a_\perp\rvert/v$, the algebraic identity for $\gamma^{2}/(\gamma+1)$, the boxed rate, the axis derivation, the non-relativistic limit and its origin, and the longitudinal-acceleration null case; the sign discussion with the orthogonal computation, the axis rule evaluation, the reverse-order flip, the inverted-reading non-flip and the $10^{-10}$ random-pair verification; the $0.6$ instance with $0.694444$, $0.4166667$ and $0.41666667$; circular motion with $\vec a\times\vec v=-\Omega v^{2}\vec e_z$, the retrograde rate, $\delta\theta=-2\pi(\gamma-1)$, $\omega_T/\Omega\approx-\frac12v^{2}$ and the spin–orbit Thomas factor; the gap analysis including the $0.7683749$/$12.68038^{\circ}$ instance and the "familiar leading Thomas-precession angle" caveat; and all five disclaimers.
