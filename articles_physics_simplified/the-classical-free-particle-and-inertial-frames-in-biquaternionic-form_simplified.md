# __The Classical Free Particle and Inertial Frames in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-classical-free-particle-and-inertial-frames-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free particle's worldline is a straight timelike line $\tilde R_\Phi=ir_t'e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ in the material sector, its four-velocity is normalized to $-1$ and its four-momentum to $-m^{2}$ by the biquaternion norm, inertial frames are unit-norm rotor conjugations, and the non-relativistic limit of a boost is not a rotation but a shear that does not preserve the norm.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, with $e_t=1$, $\vec e_{\imath}^{2}=-e_t$; $\mathbb{B}_\Phi$ the material (anti-Hermitian) sector, $\mathbb{B}_\Psi$ the informational (Hermitian) sector; $\tilde R_\Phi$ four-position; $r_t'$ the material time; $\langle\cdot\rangle_{\natural}$ the biquaternion norm; $\tau$ proper time, $\gamma=1/\sqrt{1-\vec v^{2}}=\cosh\theta_{\mathrm{rap}}$, $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ velocity; $\tilde V_\Phi$ four-velocity; $m$ mass; $\tilde P_\Phi$ four-momentum, $E$ energy, $\vec p$ momentum; $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ four-force; $\tilde U_{\mathrm{lor}}$ Lorentz rotor; $\theta_{\mathrm{rap}}$ rapidity, $V$ frame speed, $\vec u_{\mathrm b}$ boost direction, $\vec u_{\mathrm r}$ rotation axis, $\theta_{\mathrm{rot}}$ rotation angle; $\vec V$ the frame velocity vector.

## The Load-Bearing Ideas

### 1. The worldline sits in the material sector, and the norm is the interval

The four-position is $\tilde R_\Phi(r_t')=ir_t'e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z\in\mathbb{B}_\Phi$: imaginary scalar coefficient $ir_t'$, real vector part. The norm of the displacement between nearby events is the invariant interval, $\langle d\tilde R_\Phi\rangle_{\natural}=(idr_t')^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}=-dr_t'^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$, whose Lorentzian sign pattern follows from $i^{2}=-1$ rather than an independent postulate. A worldline is timelike, null or spacelike as that norm is negative, zero or positive.

### 2. Four-velocity and four-momentum are normalized by the norm

Proper time is $d\tau=dr_t'/\gamma$ with $\gamma=1/\sqrt{1-\vec v^{2}}=\cosh\theta_{\mathrm{rap}}$ and $\vec v=d\vec r/dr_t'=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$; the four-velocity is $\tilde V_\Phi=d\tilde R_\Phi/d\tau=\gamma(i e_t+\vec v)=i\gamma e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, again in the material sector. Its norm is fixed: $\tilde V_\Phi\tilde V_\Phi^{\natural}=\gamma^{2}(-1+\vec v^{2})=-1$ — a constraint selecting physical four-velocities, not an identity. The four-momentum is $\tilde P_\Phi=m\tilde V_\Phi=iE e_t+\vec p$ with $E=m\cosh\theta_{\mathrm{rap}}$ and $\vec p=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, and its norm is the mass-shell relation $\tilde P_\Phi\tilde P_\Phi^{\natural}=m^{2}\tilde V_\Phi\tilde V_\Phi^{\natural}=-m^{2}$.

### 3. The free particle is the straight line, and its causal character is frame-independent

The free particle is defined by vanishing four-force, $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde P_\Phi/d\tau=0$; with constant $m$ the four-velocity is constant and integration gives $\tilde R_\Phi(r_t')=\tilde R_{\Phi,0}+\tilde V_{\Phi,0}\tau(r_t')$, i.e. $\vec r(r_t')=\vec r_0+\vec v\,r_t'$ — Newton's first law in the algebra. Differentiating the constraint gives $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde P_\Phi^{\natural}+\tilde P_\Phi\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{\natural}=0$: a four-force can turn the four-momentum but not change its norm. A massive particle has $\tilde V_\Phi\tilde V_\Phi^{\natural}=-1<0$ and traces a timelike straight line; the three cases are invariant under frame changes because rotor conjugation preserves the norm — a boost cannot turn a timelike worldline spacelike nor create or destroy a zero divisor. In the non-relativistic limit the classification degenerates with the boost: the Galilean shear does not preserve the norm and so does not preserve the sign of $\langle\tilde R_\Phi\rangle_{\natural}$.

### 4. Inertial frames are rotors, and the relativity principle is form-invariance

An inertial frame is a split of the four-position into time and space, implemented by a unit-norm Lorentz rotor $\tilde U_{\mathrm{lor}}$ with $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}^{\natural}=e_t$, acting by conjugation $\tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}^{*}$; the set is $SL(2,\mathbb{C})$, the double cover of the restricted Lorentz group, and the action preserves $\mathbb{B}_\Phi$ and the norm. A pure boost along $\vec u_{\mathrm b}$ has the Hermitian rotor $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\in\mathbb{B}_\Psi$, with $\cosh\theta_{\mathrm{rap}}=\gamma_V$, $\sinh\theta_{\mathrm{rap}}=\gamma_VV$, $\tanh\theta_{\mathrm{rap}}=V$, $\gamma_V=1/\sqrt{1-V^{2}}$; a pure spatial rotation has the $*$-unitary real rotor $R=\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\in\mathbb{B}_H$. The relativity principle is form-invariance: a straight worldline maps to a straight one with $\tilde V_{\Phi,2}=\tilde U_{\mathrm{lor}}\tilde V_\Phi\tilde U_{\mathrm{lor}}^{*}$, the norm unchanged, so the mass-shell constraint reads the same in every frame; and frames compose by rotor multiplication, $\tilde U_2(\tilde U_1\tilde R_\Phi\tilde U_1^{*})\tilde U_2^{*}=(\tilde U_2\tilde U_1)\tilde R_\Phi(\tilde U_2\tilde U_1)^{*}$, since the norm is multiplicative.

### 5. The non-relativistic limit is a shear, not a rotation

For $V\ll1$ the rapidity is small and the boost rotor expands as $\tilde U_{\Psi,\mathrm b}=e_t+\frac{iV}{2}\vec u_{\mathrm b}+O(V^{2})$; acting on $\tilde R_\Phi$ gives $\tilde R_{\Phi,2}=\tilde R_\Phi+\frac{iV}{2}(\vec u_{\mathrm b}\tilde R_\Phi+\tilde R_\Phi\vec u_{\mathrm b})+O(V^{2})$, and since the scalar is central and the vector part anticommutes with $\vec u_{\mathrm b}$, the correction is $\frac{iV}{2}\cdot2ir_t'\vec u_{\mathrm b}=-Vr_t'\vec u_{\mathrm b}$. So $ir_{t,2}'=ir_t'+O(V^{2})$ and $\vec r_2=\vec r-\vec Vr_t'+O(V^{2})$: the Galilean transformation, time untouched and position sheared by the boost parameter $\vec V$. The limit is not a rotor conjugation, and this is checkable: a conjugation preserves the norm, while the shear gives $\langle\tilde R_{\Phi,2}\rangle_{\natural}=\langle\tilde R_\Phi\rangle_{\natural}-2r_t'\vec V\cdot\vec r+r_t'^{2}\vec V^{2}$, whose change is nonzero for a generic worldline, so no unit-norm biquaternion implements the map. This is the contraction in which every velocity is small of the Poincaré group, not a subgroup: the boosts flatten into shears. Three structures survive: the spatial rotation subgroup exactly; the time coordinate as an inert scalar parameter; and the centrality of the scalar $i$, which commutes at every order in $V$, preserving the central phase $\exp(i\theta_{\mathrm{pha}})$ and the sector exchange $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$. The free particle is also the spin-zero benchmark: configuration, velocity and momentum lie entirely in $\mathbb{B}_\Phi$, and no direction of $\mathbb{B}_\Psi$ is occupied.

## What the Article Does Not Claim

It does not claim the normalization is an identity: it is a constraint selecting physical four-velocities. It does not claim the biquaternion norm is postulated: the Lorentzian sign pattern follows from $i^{2}=-1$. It does not claim the Galilean shear is a rotor conjugation: it does not preserve the norm, and no unit-norm biquaternion implements it. It does not claim the Galilean group is a subgroup of the Poincaré group: it is the small-velocity contraction. It does not claim the free particle occupies the informational sector: it is entirely material, which is what spin zero means here.

## Five-Sentence Summary

1. The free worldline is a straight timelike line in the material sector, and the biquaternion norm is the invariant interval.
2. Four-velocity and four-momentum are normalized to $-1$ and $-m^{2}$, and the four-force is orthogonal to the four-momentum.
3. Inertial frames are unit-norm rotor conjugations forming $SL(2,\mathbb{C})$, under which the free-particle equation is form-invariant.
4. The small-$V$ boost rotor expands to first order into the Galilean shear $\vec r\mapsto\vec r-\vec Vr_t'$.
5. That shear does not preserve the norm, so it is not a rotor conjugation: the Galilean group is a contraction, though rotations, time and the central $i$ survive.

## One-Sentence Version

The free particle is a straight timelike worldline in the material sector whose norm fixes the interval and the mass shell, inertial frames are Lorentz rotors preserving that norm, and the non-relativistic boost is a norm-violating shear that no rotor can implement.

## What This Simplification Omits

- The position and parameter derivations in full; the exact boost transformation display; the spin-zero benchmark section in full; the correspondence with the standard formulation; the notation table and further reading.

Kept: the claim; the symbol list; the four-position and interval; four-velocity, four-momentum and their norms; the straight line, four-force orthogonality and causal character; frames as rotors, the boost and rotation forms, form-invariance and composition; the shear expansion, its norm change and the contraction reading, plus what survives; every non-claim.
