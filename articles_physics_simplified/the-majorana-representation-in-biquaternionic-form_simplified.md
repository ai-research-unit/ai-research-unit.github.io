# __The Majorana Representation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-majorana-representation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Majorana representation reads a spin state as a constellation of $2s$ stars on the sphere: the stars are the roots of a degree-$2s$ polynomial, equivalently the stereographic coordinates of the state's projective point, and for spin $\frac12$ the single star is exactly the Bloch vector $\vec u_x$ of the idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_x)=\frac12(e_t+i\vec u_x)$ — so the framework's contribution is organisational, exhibiting the map spinor module $\to\mathbb{CP}^{1}\to$ unit vectors as projectivisation followed by inverse stereographic projection.

**Symbols:** $\tilde\Xi=(\tilde\Xi_1,\tilde\Xi_2)$ the spinor, normalized to $2\operatorname{S}(\tilde\Xi^{\dagger}\tilde\Xi)=1$; $\theta$ polar angle, $\theta_{\mathrm{azm}}$ azimuth; $\varkappa_{\mathrm{stg}}=\tilde\Xi_2/\tilde\Xi_1$ the stereographic coordinate (a complex number or $\infty$); $\vec u_x$ a unit vector (the Bloch vector / star); $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+i\vec u)$ the idempotent; $P_{\mathrm{sp}}(z)$ the Majorana polynomial; $c_{s_z}$ the amplitude in $\lvert s,s_z\rangle$; $g$ an $\mathrm{SU}(2)$ matrix; $\theta_{\mathrm{axs}}$ a rotation angle; $\mathcal A$ the Berry connection; $\Omega_{\mathrm{sgn}}$ a solid angle; $\Theta$ the angle between two stars.

## The Load-Bearing Ideas

### 1. The stereographic coordinate is the state, modulo phase

A spin-$\frac12$ state is the spinor $\tilde\Xi=(\cos\frac\theta2,\ \sin\frac\theta2e^{i\theta_{\mathrm{azm}}})$, and its stereographic coordinate is the ratio $\varkappa_{\mathrm{stg}}=\tan\frac\theta2e^{i\theta_{\mathrm{azm}}}$, invariant under the overall phase, hence the coordinate of the state in $\mathbb{CP}^{1}$ — the Bloch sphere. The idempotent is $\tilde\Pi_{\mathrm{id},++}(\vec u_x)=\tilde\Xi\tilde\Xi^{\dagger}/(2\operatorname{S}(\tilde\Xi^{\dagger}\tilde\Xi))$ with $\vec u_x=(2\operatorname{Re}\varkappa_{\mathrm{stg}},2\operatorname{Im}\varkappa_{\mathrm{stg}},1-\lvert\varkappa_{\mathrm{stg}}\rvert^{2})/(1+\lvert\varkappa_{\mathrm{stg}}\rvert^{2})$, the standard inverse stereographic projection; $\varkappa_{\mathrm{stg}}=0$ is the north pole $\vec u_z$, $\varkappa_{\mathrm{stg}}=\infty$ the south. The relation was checked numerically: for $(\theta,\theta_{\mathrm{azm}})=(0.7,0.3),(2.1,1.4),(0.5,2.0)$ the reconstructed vector equals $(\sin\theta\cos\theta_{\mathrm{azm}},\sin\theta\sin\theta_{\mathrm{azm}},\cos\theta)$ to machine precision.

### 2. The two-to-one map discards exactly the phase

$\tilde\Xi\mapsto e^{i\theta_{\mathrm{cen}}}\tilde\Xi$ leaves $\varkappa_{\mathrm{stg}}$ unchanged and hence leaves $\vec u_x$ and the idempotent unchanged: the star is the idempotent's axis, and it cannot see the phase. This is the same loss the geometric-phase articles record: the Berry connection $\mathcal A=-\lvert\varkappa_{\mathrm{stg}}\rvert^{2}/(1+\lvert\varkappa_{\mathrm{stg}}\rvert^{2})\,d\theta_{\mathrm{azm}}=-\sin^{2}\frac\theta2\,d\theta_{\mathrm{azm}}$ is defined on the spinor, not on the star, and its integral around a loop gives the geometric phase $-\frac12\Omega_{\mathrm{sgn}}$. The representation is thus a representation of the state space as a configuration space of points, and it is precisely the geometric phase that it discards. The spinor is not an element of $\mathbb B$: it lives in the fundamental module $\mathbb C^{2}$ on which $\mathbb B\cong M_2(\mathbb C)$ acts, and the whole construction says the physical state space of a spin-$\frac12$ is $\mathbb{CP}^{1}$, with the star as its coordinate.

### 3. The Majorana polynomial and the single-star case

For spin $s$ the state $\lvert\tilde\Xi\rangle=\sum_{s_z=-s}^{s}c_{s_z}\lvert s,s_z\rangle$ is represented by $P_{\mathrm{sp}}(z)=\sum_{s_z}(-1)^{s-s_z}\binom{2s}{s+s_z}^{1/2}c_{s_z}z^{s+s_z}$, whose $2s$ complex roots are the stereographic coordinates of the $2s$ stars; a global phase multiplies $P_{\mathrm{sp}}$ by a constant and does not move the roots, and a rotation reparametrises them by a Möbius transformation while rotating the sphere rigidly. For $s=\frac12$ the polynomial is linear, $P_{\mathrm{sp}}(z)=c_{1/2}z-c_{-1/2}=\tilde\Xi_1z-\tilde\Xi_2$, with the single root $z=c_{-1/2}/c_{1/2}=\varkappa_{\mathrm{stg}}$: the Majorana representation of a spin-$\frac12$ is the Bloch sphere, and the star is the Bloch vector, not merely analogous to it. A spin coherent state, obtained by rotating the north-pole state, has its star at the single point $(\theta,\theta_{\mathrm{azm}})$.

### 4. Rotational covariance is the defining property

A rotation acts on the spinor by $g=\begin{pmatrix}a&b\\-b^{*}&a^{*}\end{pmatrix}$ with $\lvert a\rvert^{2}+\lvert b\rvert^{2}=1$ and on the star by the Möbius map $\varkappa_{\mathrm{stg}}\mapsto(a^{*}\varkappa_{\mathrm{stg}}-b^{*})/(b\varkappa_{\mathrm{stg}}+a)$, exactly the induced rotation of the sphere: the star of the rotated state is the rotated star. For a rotation about $\vec u_y$ by $\theta_{\mathrm{axs}}$ the rotor is $\tilde u=\exp(\theta_{\mathrm{axs}}\vec e_y/2)$ with $a=\cos\frac{\theta_{\mathrm{axs}}}{2}$, $b=-\sin\frac{\theta_{\mathrm{axs}}}{2}$, and the Möbius image reconstructs the $SO(3)$-rotated vector to machine precision for $\theta_{\mathrm{axs}}=0.9$ and several initial states. In the algebra the same rotation is a unit real quaternion $\tilde u\in\mathbb B_H$ acting by conjugation on the idempotent and by left multiplication on the spinor; $\mathbb B_H$ is the group of those rotations, and the idempotent is the point.

### 5. Symmetric multi-spin states and the singlet's exception

For $N$ spin-$\frac12$ particles in the symmetric subspace — a spin $N/2$ state — the constellation has $N$ stars: coherent product states put all $N$ at one point; the $W$ state has polynomial proportional to $z^{N-1}$, so $N-1$ stars at the north pole and one at the south; a Dicke state $\lvert s_{\mathrm{tot}}=N/2,s_{\mathrm{tot},z}\rangle$ has polynomial proportional to $z^{s+s_z}$, hence $s+s_z$ stars at the north pole and $s-s_z$ at the south, with the equatorial case $m=0$ having $s$ at each pole. A rotationally covariant question about a symmetric state becomes a geometric question about $N$ points. The construction applies to symmetric states only: the two-spin singlet $\frac{1}{\sqrt2}(\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle)$ has $s_{\mathrm{tot}}=0$, no symmetric polynomial of positive degree, no constellation, and is annihilated by every component of the total spin — which is why it is rotationally invariant.

### 6. Two-star geometry and the limits of the picture

The Fubini–Study distance between two spin-$\frac12$ states is $d=\arccos\lvert\langle\tilde\Xi\lvert\theta_{\mathrm{azm}}\rangle\rvert$; for stars at angle $\Theta$ the overlap is $\lvert\cos\frac\Theta2\rvert$, so $d=\frac\Theta2$ — the round-sphere metric rescaled by $\frac12$, the geometry of the sphere of radius $\frac12$. The same overlap is the measurement probability: $P(+\lvert\vec u_x,\vec u_y)=\cos^{2}\frac\Theta2=2\operatorname{S}(\tilde\Pi_{\mathrm{id},++}(\vec u_y)\tilde\Pi_{\mathrm{id},++}(\vec u_x))$, so Stern–Gerlach statistics depend only on the angle between preparation and measurement stars. Two states are orthogonal exactly when their stars are antipodal, and the antipodal map, being orientation-reversing, is not induced by any rotor but by the antiunitary spin flip. Not claimed: the Majorana representation covers pure states only — a mixed state $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert<1$ is an interior point of the Bloch ball with no unit vector to serve as a star — and the construction itself is standard physics transcribed, with the algebra adding organisation rather than new content.

## Five-Sentence Summary

1. A spin state is a constellation of $2s$ stars, the roots of its Majorana polynomial, equivalently its projective point read through stereographic coordinates.
2. For spin $\frac12$ the single star is exactly the Bloch vector, the vector part of the state's idempotent.
3. The map from spinor to star discards the overall phase, and that discarded phase is the geometric phase carried by the Berry connection.
4. Rotations act by Möbius transformations, so the star of a rotated state is the rotated star, verified to machine precision.
5. The distance between two stars is half the angle between them and the Stern–Gerlach probability is $\cos^{2}(\Theta/2)$, while mixed states and the singlet have no constellation.

## One-Sentence Version

The Majorana representation turns a spin state into stars on the sphere — for spin $\frac12$, exactly the Bloch vector — and the biquaternion framework supplies its organising map from spinor module to $\mathbb{CP}^{1}$ to unit vectors, together with the phase the star cannot see.

## What This Simplification Omits

- The introduction's list of companion articles; the what-the-algebra-adds section; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the stereographic coordinate with its numerical checks; the phase-discarding map and Berry connection; the polynomial and single-star case; Möbius covariance; the multi-spin constellations with the singlet exception; the two-star distance and probability; and the pure-state limitation.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
