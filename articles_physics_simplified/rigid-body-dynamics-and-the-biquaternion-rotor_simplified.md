# __Rigid-Body Dynamics and the Biquaternion Rotor (simplified)__

----> <a href="../articles_physics/rigid-body-dynamics-and-the-biquaternion-rotor.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A rigid body is a path $\tilde u(r_t')$ in the unit real quaternions — orientation is the rotor, angular velocity is its logarithmic derivative $\vec\omega_b=2c\,\tilde u^{\natural}d\tilde u/dr_t'$, the spherical top's kinetic energy is the biquaternion norm, and Euler's equations become the single quaternion equation $c\,d\vec L_b/dr_t'=\frac12[\vec L_b,\vec\omega_b]+\vec\tau$.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$, $\vec e_\imath^{2}=-e_t$; $\mathbb{B}_H$ the real quaternions, $\mathbb{B}_\Phi$ their vector part; $\tilde u\in\mathbb{B}_H$ a rotor with $\langle\tilde u\rangle_{\natural}=e_t$; $\theta_{\mathrm{axr}}$ a rotation angle, $\vec u$ its axis; $\tilde Q$ a vector; $\vec\omega_b,\vec\omega_s$ body- and space-frame angular velocities; $c$ light speed; $r_t'$ time; $I_\imath$ principal moments, $I(\cdot)$ the inertia operator, $\digamma_{\mathrm{inr}}$ the spherical moment; $\vec L_b,\vec L_s$ angular momenta; $T$ kinetic energy; $\vec\tau$ torque; $\epsilon_{\imath\jmath\ell}$ the Levi-Civita symbol; $\theta_{\mathrm{eul}},\theta_{\mathrm{prc}}$ spin and precession angles; $M$ mass, $g$ gravity, $l$ centre-of-mass offset; $\Omega$ the transverse rotation rate; $\langle\cdot\rangle_{\natural}$ the biquaternion norm.

## The Load-Bearing Ideas

### 1. Orientation is a rotor, and rotations compose by multiplication

A unit real quaternion, $\langle\tilde u\rangle_{\natural}=\tilde u\tilde u^{\natural}=e_t$, defines a rotation by conjugation $\tilde Q\mapsto\tilde u\tilde Q\tilde u^{*}$; for a pure vector the image is again a pure vector, and the map preserves the norm and the cross product, so it is an orientation-preserving orthogonal transformation. The body axes are $\vec e_{k,b}=\tilde u\vec e_\imath\tilde u^{*}$, and for angle $\theta_{\mathrm{axr}}$ about $\vec u$ the rotor is $\tilde u=\cos\frac{\theta_{\mathrm{axr}}}{2}+\sin\frac{\theta_{\mathrm{axr}}}{2}\vec u$, with $\tilde u\to-\tilde u$ giving the same rotation: the double cover is visible as the spinor sign. Composition is quaternion multiplication — $\tilde u_1$ followed by $\tilde u_2$ is $\tilde u_2\tilde u_1$ — and the inverse is the quaternion conjugate; matrix multiplication and Euler angles both obscure the composition law that this makes one line.

### 2. Angular velocity is the logarithmic derivative of the rotor

Differentiating the rotor gives the two logarithmic derivatives $\vec\omega_b=+2c\,\tilde u^{\natural}d\tilde u/dr_t'$ and $\vec\omega_s=+2c\,d\tilde u/dr_t'\,\tilde u^{\natural}$, both real pure quaternions: $\mathrm{Sc}(\tilde u^{\natural}d\tilde u/dr_t')=\frac12\frac{d}{dr_t'}\langle\tilde u\rangle_{\natural}=0$, so there is no scalar part. They are related by the rotor itself: $\vec\omega_s=+2c\,\tilde u(\tilde u^{\natural}d\tilde u/dr_t')\tilde u^{\natural}=\tilde u\vec\omega_b\tilde u^{*}$, the biquaternion form of the statement that the two angular velocities differ by a rotation. On a fixed axis, with $\tilde u=\exp(+\frac12\omega r_t'\vec u/c)$, both formulas give $\omega\vec u$ — the physical angular velocity, as they must. Inverting gives the rotor equation $d\tilde u/dr_t'=+\frac{1}{2c}\tilde u\vec\omega_b=+\frac{1}{2c}\vec\omega_s\tilde u$: linear in $\tilde u$ for a given angular-velocity history, and the bridge between dynamics and orientation.

### 3. Kinetic energy, angular momentum, and the inertia form

The inertia tensor acts in the principal body frame as $I(\vec\omega_b)=\sum_\imath I_\imath\omega_\imath\vec e_\imath$, and $T=-\frac12\mathrm{Sc}(\vec\omega_b\vec L_b)=\frac12\sum_\imath I_\imath\omega_\imath^{2}$ with $\vec L_b=I(\vec\omega_b)$; the quadratic form is negative-definite because for pure real quaternions $\mathrm{Sc}(\vec a\vec b)=-\vec a\cdot\vec b$. For the spherical top, $I_1=I_2=I_3=\digamma_{\mathrm{inr}}$ and $T=\frac{\digamma_{\mathrm{inr}}}{2}\vec\omega^{2}=\frac{\digamma_{\mathrm{inr}}}{2}\langle\vec\omega_b\rangle_{\natural}$, with $\vec L_b=\digamma_{\mathrm{inr}}\vec\omega_b$: the kinetic energy is the biquaternion norm of the body angular velocity. For a torque-free body both the norm $\langle\vec L\rangle_{\natural}=\vec L^{2}$ and the energy are conserved; the first's level set is a sphere, the second's an ellipsoid, and the body-frame motion is their intersection — Poinsot's picture, with the two canonical quadratic forms of the algebra at work in one problem.

### 4. Euler's equations are one quaternion equation

For pure real quaternions the vector part of the product is the cross product, $\mathrm{Ve}(\vec\omega_b\vec L_b)=\vec\omega\times\vec L=\frac12[\vec\omega_b,\vec L_b]$, so the body-frame Euler equation $c\,d\vec L/dr_t'+\vec\omega\times\vec L=\vec\tau$ becomes $c\,d\vec L_b/dr_t'=\frac12[\vec L_b,\vec\omega_b]+\vec\tau$. Torque-free, $c\,d\vec L_b/dr_t'=\frac12[\vec L_b,\vec\omega_b]$, whose bracket is $\vec L_b\times\vec\omega_b$, perpendicular to both: in the body frame the angular momentum precesses about the instantaneous angular velocity. With $\vec L_b=I(\vec\omega_b)$ and $I$ constant in the body frame, $c\,I(d\vec\omega_b/dr_t')+\frac12[\vec\omega_b,I(\vec\omega_b)]=\vec\tau$, Euler's equation in the principal frame; in the space frame the torque-free statement is simply $c\,d\vec L_s/dr_t'=0$ with $\vec L_s=\tilde u\vec L_b\tilde u^{*}$.

### 5. The free symmetric top in closed form

With $I_1=I_2=I_\perp$ and $I_3$ the moment about the symmetry axis, the torque-free principal equations give $\omega_3$ constant and, with $\Omega=\frac{I_3-I_\perp}{I_\perp}\omega_3$, $d\omega_1/dr_t'=-\frac{\Omega}{c}\omega_2$ and $d\omega_2/dr_t'=\frac{\Omega}{c}\omega_1$, so $\omega_1+i\omega_2=(\omega_1(0)+i\omega_2(0))\exp(i\theta_{\mathrm{pwt}})$ with $\theta_{\mathrm{pwt}}=\omega r_t'/c$ real. The body-frame angular velocity has constant component along the symmetry axis and rotates in the transverse plane at $\Omega$; the polhode is a circle about the symmetry axis. The rotor is a product of one-parameter subgroups, $\tilde u(r_t')=\exp(+\frac{\theta_{\mathrm{prc}}}{2}\vec e_z)\exp(+\frac{\theta}{2}\vec e_y)\exp(+\frac{\theta_{\mathrm{eul}}}{2}\vec e_z)$, with $\theta$ constant, $d\theta_{\mathrm{eul}}/dr_t'=-\Omega/c$, $d\theta_{\mathrm{prc}}/dr_t'=\frac{\omega_3+\Omega}{c\cos\theta}$: two time-dependent factors and one constant. The general free top with $I_1,I_2,I_3$ all distinct is not a one-parameter subgroup; its solution is Euler's problem.

### 6. The heavy top and what is structural

Adding gravity with the centre of mass displaced along the symmetry axis gives the Lagrange top with $\mathrm{Lag}=\frac12I_\perp((c\,d\theta/dr_t')^{2}+(c\,d\theta_{\mathrm{prc}}/dr_t')^{2}\sin^{2}\theta)+\frac12I_3(c\,d\theta_{\mathrm{eul}}/dr_t'+c\,d\theta_{\mathrm{prc}}/dr_t'\cos\theta)^{2}-Mgl\cos\theta$; the cyclic angles give conserved $p_{\theta_{\mathrm{eul}}}$ and $p_{\theta_{\mathrm{prc}}}$, and the problem reduces to one-dimensional motion in $V_{\mathrm{eff}}(\theta)=\frac{(p_{\theta_{\mathrm{prc}}}-p_{\theta_{\mathrm{eul}}}\cos\theta)^{2}}{2I_\perp\sin^{2}\theta}+Mgl\cos\theta$ with $\frac12I_\perp(c\,d\theta/dr_t')^{2}+V_{\mathrm{eff}}=E$ — nutation with simultaneous precession and spin. What is structural rather than familiar: the rotor with its visible double cover; the angular velocity as a logarithmic derivative lying in the real vector part; the spherical top's energy as the biquaternion norm; Euler's equations as one quaternion equation with the commutator twice the cross product; and $\vec L^{2}$ conservation as norm conservation, with Poinsot's construction the intersection of a norm sphere and an energy ellipsoid.

## What the Article Does Not Claim

It does not claim the standard results as new: Euler's equations, the symmetric-top solution, the Lagrange top, Poinsot's construction and the elliptic solution of the general free top are classical rigid-body mechanics, cited as such. It does not claim a closed-form one-parameter solution for the general free top, where the three principal moments are distinct. It does not claim the inertia form is the biquaternion norm in general: a general inertia tensor is a positive-definite symmetric deformation of it, and only the spherical top's energy is the norm itself.

## Five-Sentence Summary

1. Orientation is a unit rotor acting by conjugation, with rotations composing by quaternion multiplication and the double cover visible as a sign.
2. Angular velocity is the logarithmic derivative of the rotor, body and space versions related by the rotor, and the rotor equation is its inverse.
3. The kinetic energy is the inertia form of the angular velocity and the biquaternion norm for the spherical top, with norm and energy conserved.
4. Euler's equations are one quaternion equation whose commutator is twice the cross product.
5. The free symmetric top is integrable in closed form as a product of one-parameter subgroups, and the heavy top reduces to one-dimensional motion in an effective potential.

## One-Sentence Version

Rigid-body motion is a rotor path whose logarithmic derivative is the angular velocity, whose spherical-top energy is the biquaternion norm, and whose Euler equations become one quaternion equation, with the symmetric top integrable in closed form.

## What This Simplification Omits

- The standard-form recap; the Euler-angle parametrisation; the elliptic solution of the general free top; the notation table and further reading; the summary's itemised restatement.

Kept: the claim; the symbol list; the rotor, double cover and composition; both angular velocities, their relation, the fixed-axis check and the rotor equation; the inertia form, spherical-top norm, the two integrals and Poinsot's picture; Euler's equation in body and space frames; the symmetric-top frequencies and rotor product; the Lagrange top's Lagrangian and effective potential; the structural list; every non-claim.
