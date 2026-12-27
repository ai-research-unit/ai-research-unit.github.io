# __The Boost of an Electromagnetic Plane Wave as a Rotation and a Dilation (simplified)__

----> <a href="../articles_physics/the-boost-of-an-electromagnetic-plane-wave-as-a-rotation-and-a-dilation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A Lorentz boost acting on a plane wave is, in the biquaternion algebra, exactly a rotation of physical space times a dilation: $\tilde P_{\Phi,2}=\exp(d)\tilde u\tilde P_\Phi\tilde u^*$ with $\exp(d)=\cosh\theta_{\mathrm{rap}}-\cos\theta_{\mathrm{wav}}\sinh\theta_{\mathrm{rap}}$ — so the Doppler shift, aberration and polarisation rotation are one formula, not three effects.

**Symbols:** $\tilde P_\Phi=\omega(i+\vec u_\Phi)$ the null wave element, with $\omega$ the angular frequency and $\vec u_\Phi$ the unit propagation direction; $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ the boost rotor of rapidity $\theta_{\mathrm{rap}}$ along the unit real vector $\vec u_{\mathrm b}$ (pointing opposite to the velocity); $\theta_{\mathrm{wav}}$ the angle between $\vec u_{\mathrm b}$ and $\vec u_\Phi$; $\tilde D$ the real-quaternion factor; $\exp(d)$ the dilation, $\tilde u$ a unit real quaternion (a rotation rotor); $\tilde F$ the null field strength.

## The Load-Bearing Ideas

### 1. The pacwoman lemma

A null element of the form $i+\vec u_\Phi$ "gobbles" factors of $\vec u_\Phi$: for unit real $\vec u_\Phi$, $\vec u_\Phi(i+\vec u_\Phi)=(i+\vec u_\Phi)\vec u_\Phi=i(i+\vec u_\Phi)$, because $\vec u_\Phi\vec u_\Phi=-e_t$ and $i$ is central. In other words right multiplication by $\vec u_\Phi$ acts on $i+\vec u_\Phi$ exactly as multiplication by the scalar $i$ does. This is why the wave element is null: $\tilde P_\Phi^\natural=\omega(i-\vec u_\Phi)$ and $\langle\tilde P_\Phi\rangle_\natural=\omega^2(i+\vec u_\Phi)(i-\vec u_\Phi)=\omega^2(i^2-\vec u_\Phi\vec u_\Phi)=\omega^2(-1+1)=0$. Geometrically the element $e_t+i\vec u_\Phi$ is a null flag — a lightlike direction together with a plane containing it — with the direction as flagpole, and the flagpole is also a pure state.

### 2. The boost factors into a real quaternion

For every unit real $\vec u_{\mathrm b}$ and $\vec u_\Phi$, $\tilde U_{\Psi,\mathrm b}(i+\vec u_\Phi)=(\cosh\frac{\theta_{\mathrm{rap}}}{2}+\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\vec u_\Phi)(i+\vec u_\Phi)$: expanding the left side, the second term uses the lemma in the form $i(i+\vec u_\Phi)=\vec u_\Phi(i+\vec u_\Phi)$, so $i\vec u_{\mathrm b}(i+\vec u_\Phi)=\vec u_{\mathrm b}\vec u_\Phi(i+\vec u_\Phi)$ and both terms carry the common factor $i+\vec u_\Phi$. The remaining factor $\tilde D=\cosh\frac{\theta_{\mathrm{rap}}}{2}+\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\vec u_\Phi$ contains no N-null element: it is a real quaternion. Since $\vec u_{\mathrm b}\vec u_\Phi=-\cos\theta_{\mathrm{wav}}e_t+\vec u_{\mathrm b}\times\vec u_\Phi$ with $\cos\theta_{\mathrm{wav}}=\vec u_{\mathrm b}\cdot\vec u_\Phi$, one has $\tilde D=(\cosh\frac{\theta_{\mathrm{rap}}}{2}-\sinh\frac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}})e_t+\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\times\vec u_\Phi$ and $\tilde D\tilde D^\natural=(\cosh\theta_{\mathrm{rap}}-\sinh\theta_{\mathrm{rap}}\cos\theta_{\mathrm{wav}})e_t$, using $|\vec u_{\mathrm b}\times\vec u_\Phi|^2=\sin^2\theta_{\mathrm{wav}}$. Every real quaternion of positive norm is a positive scalar times a unit real quaternion, so $\tilde D=\exp(d/2)\tilde u$ with $\exp(d)=\cosh\theta_{\mathrm{rap}}-\cos\theta_{\mathrm{wav}}\sinh\theta_{\mathrm{rap}}$ — the relativistic Doppler factor of a wave at angle $\theta_{\mathrm{wav}}$ to the boost — and $\tilde u$ a rotation rotor. Since $\tilde u$ is real, $\tilde u^*=\tilde u^{-1}$, so its action is a rotation of physical space and $\exp(d)$ is a dilation: a boost of a wave is not a mixture of effects but one rotation and one scale.

### 3. The rotation angle, and aberration

The rotation is about the axis $\vec u_b$ along $\vec u_{\mathrm b}\times\vec u_\Phi$ (when the cross product does not vanish), with $\tilde u=\cos\frac\theta2+\sin\frac\theta2\vec u_b$ and $\tan\frac\theta2=\frac{\sinh\frac{\theta_{\mathrm{rap}}}{2}\sin\theta_{\mathrm{wav}}}{\cosh\frac{\theta_{\mathrm{rap}}}{2}-\sinh\frac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}}}$, read off from $\tilde D=\exp(d/2)\tilde u$ by comparing scalar parts and magnitudes. It acts on the propagation direction by rotating it in the plane of $\vec u_{\mathrm b}$ and $\vec u_\Phi$, which is the algebraic form of aberration: $\tilde u\vec u_\Phi\tilde u^*=\cos\theta\vec u_\Phi-\sin\theta\vec u_e$ with $\vec u_e=(\vec u_{\mathrm b}-\cos\theta_{\mathrm{wav}}\vec u_\Phi)/\sin\theta_{\mathrm{wav}}$ the unit transverse direction from $\vec u_\Phi$ toward $\vec u_{\mathrm b}$. The sign is the one fixed by the series' boost rotor, whose parameter $\vec u_{\mathrm b}$ points opposite to the velocity, so $\vec u_\Phi$ moves away from $\vec u_{\mathrm b}$ and hence toward the velocity.

### 4. The two limits

| case | condition | dilation | rotation |
| --- | --- | --- | --- |
| transverse | $\vec u_{\mathrm b}\cdot\vec u_\Phi=0$ | $\exp(d)=\cosh\theta_{\mathrm{rap}}=\gamma$ | $\tan\frac\theta2=\tanh\frac{\theta_{\mathrm{rap}}}{2}$, with $\exp(d/2)=\cosh\frac{\theta_{\mathrm{rap}}}{2}/\cos\frac\theta2$ |
| parallel | $\vec u_{\mathrm b}\times\vec u_\Phi=0$ | $\exp(d)=\cosh\theta_{\mathrm{rap}}\mp\sinh\theta_{\mathrm{rap}}=\exp(\mp\theta_{\mathrm{rap}})$ for $\vec u_\Phi=\pm\vec u_{\mathrm b}$ | none, $\theta=0$ |

The transverse dilation is the transverse Doppler factor: a wave crossing the boost perpendicular to it is blueshifted by $\gamma$, with no first-order term; the transverse rotation is the aberration drag of such a ray. In the parallel case the axis is undefined and the boost is a pure dilation.

### 5. The field transforms the same way

The field strength of a source-free plane wave is a null pure vector tied to the wave element by the annihilation condition $\tilde P_\Phi\tilde F=0$, and under the same boost $\tilde U_{\Psi,\mathrm b}^\natural\tilde F\tilde U_{\Psi,\mathrm b}=\exp(d)\tilde u\tilde F\tilde u^*$. The verification is direct: with $\tilde F_0=i\vec E_0-\vec B_0$, $\vec E_0\perp\vec u_\Phi$ and $\vec H_0=Z_0^{-1}\vec u_\Phi\times\vec E_0$, the identity holds for both polarisations. The consequence is that the electric and magnetic fields are rotated and rescaled by the same $\tilde u$ and $\exp(d)$, so the polarisation direction, the propagation direction and the polarisation ellipse are all carried by the same rotation, and the Poynting vector and energy density inherit the same similarity.

### 6. What the identity does not say

The rotation $\tilde u$ is a rotation of physical space, not a Lorentz transformation of spacetime: the Lorentz character of the boost has been entirely absorbed into the dilation and the rotation, and this is possible only because the wave is null — for a massive particle the boost of a timelike four-velocity mixes temporal and spatial components irreducibly, and no dilation and rotation of three-space reproduces it, so the reduction is a property of light, not of the Lorentz group. The identity is also an identity of the vacuum algebra, where the source-free system is Lorentz covariant and the field strength transforms in the bivector representation; in a material medium the Lorentz action on the field needs the constitutive relations, and the wave element and boost rotor are unaffected because they are kinematic, but the field statement is a vacuum statement.

## What the Article Does Not Claim

- It does not present the rotation as a Lorentz transformation of spacetime.
- It does not extend the reduction to a massive particle.
- It does not establish the field statement in a material medium.

## Five-Sentence Summary

1. The plane wave is the N-null element $\omega(i+\vec u_\Phi)$, whose nullity follows from the pacwoman lemma $\vec u_\Phi(i+\vec u_\Phi)=i(i+\vec u_\Phi)$.
2. A boost multiplies that element by the real quaternion $\tilde D=\cosh\frac{\theta_{\mathrm{rap}}}{2}+\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\vec u_\Phi$, which contains no null factor.
3. Every positive-norm real quaternion factors as $\exp(d/2)\tilde u$, giving $\exp(d)=\cosh\theta_{\mathrm{rap}}-\cos\theta_{\mathrm{wav}}\sinh\theta_{\mathrm{rap}}$, the Doppler factor, and a rotation rotor $\tilde u$.
4. The rotation is about $\vec u_{\mathrm b}\times\vec u_\Phi$ with $\tan\frac\theta2=\frac{\sinh\frac{\theta_{\mathrm{rap}}}{2}\sin\theta_{\mathrm{wav}}}{\cosh\frac{\theta_{\mathrm{rap}}}{2}-\sinh\frac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}}}$, and it reproduces aberration; transverse boosts give $\gamma$ and $\tanh\frac{\theta_{\mathrm{rap}}}{2}$, parallel boosts give a pure dilation $\exp(\mp\theta_{\mathrm{rap}})$.
5. The null field strength transforms by the same rotation and dilation, and the rotation is of physical space, in vacuum only.

## One-Sentence Version

Boosting a plane wave multiplies its null wave element by a real quaternion that factors into one dilation, $\exp(d)=\cosh\theta_{\mathrm{rap}}-\cos\theta_{\mathrm{wav}}\sinh\theta_{\mathrm{rap}}$, and one spatial rotation, so the Doppler shift, aberration and polarisation rotation are a single rotation-and-dilation.

## What This Simplification Omits

- The proof of the factorisation in full, the flag and flagpole construction, the polarisation verification detail, and the summary, notation table and further reading.

Kept: the claim; the symbol list; the pacwoman lemma with its nullity computation and the flag remark; the factorisation, the real-quaternion form, the norm computation, the Doppler factor and the rotation-dilation reading; the axis, angle, aberration formula and sign convention; the transverse and parallel limits with $\gamma$, $\tanh\frac{\theta_{\mathrm{rap}}}{2}$ and $\exp(\mp\theta_{\mathrm{rap}})$; the field identity with its conditions; and both cautions.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the propagation direction of the wave, which is null, and the projection read is the helicity weight. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the null wave vector is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to the frequency, so the axis names one ray and its opposite is the other projector. The identity of the two rays with the two projectors is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
