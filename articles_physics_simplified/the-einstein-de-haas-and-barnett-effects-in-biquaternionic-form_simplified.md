# __The Einstein–de Haas and Barnett Effects in Biquaternionic Form (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-einstein-de-haas-and-barnett-effects-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One gyromagnetic coupling $\vec\mu=\gamma\vec S$ under total-angular-momentum conservation produces both effects — reversing a ferromagnet's magnetization rotates it, $d\vec\omega/dr_t'=-\frac{1}{\gamma I}d\vec\mu/dr_t'$, and rotating a body magnetizes it, $\vec M=(\xi/\gamma)\vec\omega$ — because in the rotating frame the spin sees the effective field $\vec B_{\mathrm{eff}}=\vec B+\vec\omega/\gamma$, and the two effects are the two derivatives of a single bilinear $U_{\mathrm{rot}}=-\vec\Omega\cdot\vec S$.

**Symbols:** $\vec\mu$ magnetic moment, $\vec S$ spin angular momentum, $\gamma=g\frac{q}{2m}$ the gyromagnetic ratio, $g$ the gyromagnetic factor, $q$ charge, $m$ mass; $\vec L=I\vec\omega$ mechanical angular momentum, $I$ moment of inertia, $\vec\omega$ angular velocity; $\vec J=\vec S+\vec L$ total; $r_t'=ct$ the material time; $\tilde u$ the unit real orientation rotor, $\theta_{\mathrm{rat}}$ its angle; $\vec B$ the field, $\vec B_{\mathrm{eff}}$ the effective field; $\vec M$ magnetization, $\xi$ susceptibility; $\kappa$ torsional constant, $\tau$ torque; $\vec\Omega$ a frame's angular velocity; $F$ free energy.

## The Load-Bearing Ideas

### 1. Total angular momentum conservation is the whole Einstein–de Haas mechanism

A body of mass $m$ and moment of inertia $I$ rotating at $\vec\omega$ carries $\vec L=I\vec\omega$, and if magnetized it carries $\vec S=\vec\mu/\gamma$; for an isolated body $d\vec J/dr_t'=0$ with $\vec J=\vec S+\vec L$, hence $d\vec S/dr_t'=-d\vec L/dr_t'$. A change of moment changes the spin by $\delta\vec S=\delta\vec\mu/\gamma$ and the mechanical angular momentum by $\delta\vec L=-\frac{1}{\gamma}\delta\vec\mu$ — the Einstein–de Haas effect. The reverse reading, rotation producing magnetization, is the reciprocal of the same coupling, not a second conservation law.

### 2. The rotor algebra of a spinning body

The orientation is a unit real quaternion $\tilde u(r_t')$ with $\tilde u\tilde u^{*}=e_t$, and a body-fixed vector is carried to the laboratory by rotor conjugation; for constant rotation about a fixed unit axis $\vec u$, $\tilde u=\exp(\frac{\theta_{\mathrm{rat}}}{2}\sum_{\imath}\vec u_{\imath}\vec e_{\imath})=\cos\frac{\theta_{\mathrm{rat}}}{2}e_t+\sin\frac{\theta_{\mathrm{rat}}}{2}\sum_{\imath}\vec u_{\imath}\vec e_{\imath}$, rotating body vectors through $\theta_{\mathrm{rat}}$ right-handedly. Differentiating gives the angular velocity: for the fixed-axis rotor with $\theta_{\mathrm{rat}}=\omega r_t'$, $d\tilde u/dr_t'=\frac{\omega}{2}\sum_{\imath}\vec u_{\imath}\vec e_{\imath}\tilde u=\frac12\vec\omega\tilde u$; in general $\vec\omega=2d\tilde u/dr_t'\,\tilde u^{*}$, a pure real quaternion. Acting on a material vector this reproduces $d\vec r/dr_t'=\frac12[\vec\omega,\vec r]=\vec\omega\times\vec r$, the rigid-rotation velocity field. The body-frame angular velocity is $\vec\omega_{\mathrm{body}}=\tilde u^{*}\vec\omega\tilde u=2\tilde u^{*}d\tilde u/dr_t'$, and the rotor equation reads $d\tilde u/dr_t'=\frac12\vec\omega\tilde u=\frac12\tilde u\vec\omega_{\mathrm{body}}$, the two forms differing by the placement of the rotor.

### 3. The Einstein–de Haas equation and its measurement

With $\vec S=\vec\mu/\gamma$ and $\vec L=I\vec\omega$, conservation gives $d\vec\omega/dr_t'=-\frac{1}{\gamma I}d\vec\mu/dr_t'$: the angular velocity is proportional to the rate of change of the moment, with coefficient $-1/(\gamma I)$. Reversing the magnetization, $\delta\vec\mu=-2\vec\mu_0$, makes the body turn, and the change is described by a rotation rotor $\mathcal U_{\mathrm{rot}}=\exp(\frac{\delta\theta}{2}\vec u_{\imath}\vec e_{\imath})$ with $\delta\theta\propto-\delta\mu/(\gamma I)$: the body's orientation is the conjugate variable to its magnetic moment. In the torsional-oscillation experiment a fiber of constant $\kappa$ turns the angular impulse into an oscillation of amplitude $\theta_{\mathrm{max}}=\delta L/\sqrt{\kappa I}$, with $\int\tau\,dr_t'=\delta L=-\frac1\gamma\delta\mu$, so the measurement gives $\gamma$ and hence $g=2m\gamma/q$ directly. The historical outcome is $g\approx2$, close to $q/m$ and not the orbital $q/2m$: the magnetization of iron is carried by intrinsic spin.

### 4. The Barnett effect: the rotation acts as a field

In the frame rotating with the body, $d\vec S_{\mathrm{rot}}/dr_t'=\gamma\vec S\times\vec B-\vec\omega\times\vec S=\vec S\times(\gamma\vec B+\vec\omega)$, so the spin behaves as if the field were $\vec B_{\mathrm{eff}}=\vec B+\vec\omega/\gamma$; the term $\vec\omega/\gamma$ is the Barnett field, and with no applied field the spin precesses about the rotation axis exactly as it would about a field. Thermal equilibrium in the rotating frame is equilibrium in the effective field, so $\vec M=\xi\vec B_{\mathrm{eff}}=\xi(\vec B+\vec\omega/\gamma)$, and in zero applied field $\vec M=\frac{\xi}{\gamma}\vec\omega$, the Barnett magnetization, along the rotation axis when $\gamma$ is positive and opposed when negative. The magnitude is small: a body at $1.351\times10^{-41}$, $\omega=8.487\times10^{-41}$, gives protons $\lvert\vec\omega/\gamma_p\rvert=8.487\times10^{-41}/3.104\times10^{18}\approx2.7\times10^{-59}$, some fifty-nine decades down. In the algebra the same rotor that carries the body into the laboratory has its logarithmic derivative entering the spin's equation: the fictitious field $\vec\omega/\gamma$, the Larmor generator and the rotor's derivative are one generator written three ways.

### 5. Reciprocity: one bilinear, two derivatives

In the rotating frame the moment–rotation coupling is $U_{\mathrm{rot}}=-\vec\Omega\cdot\vec S=-\frac1\gamma\vec\mu\cdot\vec\Omega$, the exact analogue of $U_{\mathrm{mag}}=-\vec\mu\cdot\vec B$. Two opposite rotations must not be conflated — the rotation whose coupling mimics a given field, and the rotation of the body frame. The two effects are the two derivatives: $\delta U_{\mathrm{rot}}/\delta\vec\mu=-\vec\Omega/\gamma$ (rotation produces magnetization) and $\delta U_{\mathrm{rot}}/\delta\vec\Omega=-\vec\mu/\gamma$ (magnetization produces rotation), with the same coefficient $1/\gamma$, so a measurement of either determines the other. Formally $\frac{\partial^{2}F}{\partial\mu_i\partial\Omega_j}=-\frac1\gamma\delta_{ij}$: one free energy's two symmetric derivatives. Both effects therefore measure the same intrinsic $\gamma$: $g=1$ for orbital magnetism, the intrinsic value for a ferromagnet.

## What the Article Does Not Claim

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

It does not claim two independent interactions: the coupling is one bilinear, and the effects are its two derivatives. It does not claim the reverse effect needs a second conservation law: it is the reciprocal reading of the same one. It does not claim the two rotations are the same: the rotation mimicking a field and the body-frame rotation must not be conflated. It does not claim a quantum treatment: the spin precesses classically in the effective field and couples by total-angular-momentum conservation. It does not claim a large Barnett effect: it is $2.7\times10^{-59}$ at $1.351\times10^{-41}$ for protons.

## Five-Sentence Summary

1. Conservation of $\vec J=\vec S+\vec L$ converts a change of magnetic moment into a change of mechanical angular momentum, $\delta\vec L=-\delta\vec\mu/\gamma$.
2. The body's orientation is a unit real rotor whose derivative defines the angular velocity, in space or body frame.
3. The Einstein–de Haas equation $d\vec\omega/dr_t'=-\frac{1}{\gamma I}d\vec\mu/dr_t'$ is read in a torsional-oscillation experiment, which finds $g\approx2$.
4. In the rotating frame the spin sees $\vec B_{\mathrm{eff}}=\vec B+\vec\omega/\gamma$, giving the Barnett magnetization $\vec M=(\xi/\gamma)\vec\omega$, $2.7\times10^{-59}$ at $1.351\times10^{-41}$.
5. Both effects are the two derivatives of one spin-rotation bilinear $U_{\mathrm{rot}}=-\vec\Omega\cdot\vec S$, so either measures the same $\gamma$.

## One-Sentence Version

The Einstein–de Haas and Barnett effects are the two derivatives of a single spin-rotation coupling: total-angular-momentum conservation turns a magnetization change into a rotation at rate $-d\vec\mu/(\gamma I\,dr_t')$, and the rotating frame's effective field $\vec B+\vec\omega/\gamma$ turns a rotation into the magnetization $(\xi/\gamma)\vec\omega$.

## What This Simplification Omits

- The detailed gyromagnetic-coupling introduction; the body-frame/space-frame discussion in full; the quantum-relation section; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the conservation argument; the rotor algebra and angular velocity; the Einstein–de Haas equation and its measurement with $g\approx2$; the Barnett field, magnetization and $1.351\times10^{-41}$/$8.487\times10^{-41}$/$2.7\times10^{-59}$ numbers; the reciprocity bilinear and cross-derivative; every non-claim.
