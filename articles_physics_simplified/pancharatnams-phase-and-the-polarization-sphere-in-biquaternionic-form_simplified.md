# __Pancharatnam's Phase and the Polarization Sphere in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/pancharatnams-phase-and-the-polarization-sphere-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coherence biquaternion $\tilde{Ϛ}_\Psi=\frac12(S_0e_t+i\sum_{\imath} S_{\imath}\vec e_{\imath})$ carries the Stokes parameters, its norm cone $\langle\tilde{Ϛ}_\Psi\rangle_{\natural}=0$ is the Poincaré sphere of fully polarized states, and Pancharatnam's in-phase criterion defines a connection on that cone with curvature $-\frac12$ the area form — so the phase around a circuit is minus half the enclosed solid angle.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$, $\vec e_{\imath}^{2}=-e_t$; $\mathbb{B}_\Psi$ the Hermitian sector; $S_0$ the total intensity, $\vec S=(S_1,S_2,S_3)$ the Stokes vector; $\tilde{Ϛ}_\Psi$ the coherence biquaternion, $\rho$ the coherence matrix, $\vec J$ the Jones vector; $\langle\cdot\rangle_{\natural}$ the indefinite biquaternion norm; $P$ the degree of polarization; $\theta$ the polar angle, $\theta_{\mathrm{azm}}$ the azimuth; $\mathcal A$ the Pancharatnam connection, $\mathcal F$ its curvature; $\theta_{\mathrm{sol}}$ the enclosed solid angle; $\gamma_{\mathrm{Panch}}$ the Pancharatnam phase; $\theta_{\mathrm{stk}},\beta,\gamma$ the angles of a spherical triangle.

## The Load-Bearing Ideas

### 1. The coherence biquaternion and its indefinite norm

A beam's polarization is encoded in its coherence matrix, Hermitian, positive semidefinite and of unit trace; as a biquaternion it is $\tilde{Ϛ}_\Psi=\frac12(S_0e_t+iS_1\vec e_x+iS_2\vec e_y+iS_3\vec e_z)$, Hermitian because the units $\vec e_{\imath}$ are anti-Hermitian and $i\vec e_{\imath}$ is Hermitian, with real coefficients. Its biquaternion norm is $\langle\tilde{Ϛ}_\Psi\rangle_{\natural}=\frac14(S_0^{2}-S_1^{2}-S_2^{2}-S_3^{2})=\frac14(S_0^{2}-\vec S^{2})$ — the algebra's indefinite form on $\mathbb{B}_\Psi$ — and the degree of polarization is $P^{2}=1-\frac{4\langle\tilde{Ϛ}_\Psi\rangle_{\natural}}{S_0^{2}}$. So the unpolarized state $S_0\neq0$, $\vec S=0$ is the centre of the ball, the partially polarized states are the interior points $0<P<1$, and the pure states are the boundary.

### 2. The cone is the Poincaré sphere

Fully polarized means $P=1$, that is $\langle\tilde{Ϛ}_\Psi\rangle_{\natural}=0$: the biquaternion-norm cone of $\mathbb{B}_\Psi$, which is exactly the cone of idempotents, since a rank-one idempotent satisfies $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ and has vanishing norm. After normalisation $S_0=1$ the condition is $S_1^{2}+S_2^{2}+S_3^{2}=1$, the Poincaré sphere, so fully polarized states, the biquaternion-norm cone of $\mathbb{B}_\Psi$ and the Poincaré sphere are one object — and the same cone is the Hermitian idempotent sphere of the sector. In the algebra the two optical elements are an idempotent and a rotor: a polarizer transmitting $\vec u$ is the rank-one idempotent, and a phase shifter is a rotor — the contrast between the two is the content of the construction.

### 3. Pancharatnam's criterion is not transitive, and that is the phase

For Jones vectors $\vec J_A,\vec J_B$, the interference term of $\lvert\vec J_A+\vec J_B\rvert^{2}$ is $2\,\mathrm{Re}\langle A|B\rangle$, so Pancharatnam defines the phase difference as $\arg\langle A|B\rangle=\arg(\vec J_A^{\dagger}\vec J_B)$, with states in phase when the overlap is real and positive. The criterion is not transitive: if $A$ is in phase with $B$ and $B$ with $C$, $A$ need not be in phase with $C$, because $\langle A|B\rangle\langle B|C\rangle\langle C|A\rangle$ is in general complex. Its argument is the Pancharatnam phase of the circuit, $\gamma_{\mathrm{Panch}}=-\arg(\langle A|B\rangle\langle B|C\rangle\langle C|A\rangle)$ — a property of the closed circuit of polarization states and not of the individual overlaps, and the discrete version of a connection's holonomy.

### 4. The connection and the half-solid-angle rule

In the circular basis $(E_R,E_L)=(\cos\frac\theta2,\ \sin\frac\theta2\exp(i\theta_{\mathrm{azm}}))$ normalised to $S_0=1$, the derivatives give $\langle J|\partial_\theta J\rangle=0$ and $\langle J|\partial_{\theta_{\mathrm{azm}}}J\rangle=i\sin^{2}\frac\theta2$, so the connection is $\mathcal A=i\langle J|dJ\rangle=-\sin^{2}\frac\theta2\,d\theta_{\mathrm{azm}}=-\frac12(1-\cos\theta)d\theta_{\mathrm{azm}}$. The in-phase condition $\mathrm{Im}\langle J|dJ/dr_t'\rangle=0$ is precisely the horizontality of Pancharatnam transport — the optical analogue of parallel transport — and the residual phase depends only on closed circuits, since re-phasing the representatives changes only the individual overlaps. The curvature is $\mathcal F=d\mathcal A=-\frac12\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}=-\frac12 d\theta_{\mathrm{sol}}$, a constant multiple of the area form, so by Stokes' theorem $\gamma_{\mathrm{Panch}}=\oint\mathcal A=\iint_{\text{enclosed}}\mathcal F=-\frac12\theta_{\mathrm{sol,enclosed}}$: Pancharatnam's half-solid-angle rule. The factor $\frac12$ is the mark of the double cover: the curvature is half the area form, so the total flux over the whole sphere is $2\pi$ rather than $4\pi$.

### 5. Two checks, the three-polarizer experiment, and the norm reading

Latitude circle: for constant polar angle $\theta_0$, $\gamma_{\mathrm{Panch}}=-\frac12(1-\cos\theta_0)\cdot2\pi=-\frac12\theta_{\mathrm{sol}}$ with $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$ the cap's solid angle, and accumulating the discrete overlaps around the circle reproduces it. Spherical triangle: $\arg(\langle A|B\rangle\langle B|C\rangle\langle C|A\rangle)=+\theta_{\mathrm{sol},ABC}/2$ for the orientation $A\to B\to C$, hence $\gamma_{\mathrm{Panch}}=-\theta_{\mathrm{sol},ABC}/2$, and Girard's theorem $\theta_{\mathrm{sol},ABC}=\theta_{\mathrm{stk}}+\beta+\gamma-\pi$ turns the phase into a sum of the triangle's angles — which is why the effect is measurable: those angles are the polarizer orientations in the laboratory. The experiment is three polarizers with axes $A$, $B$, $C$ and an analyser; the transmitted amplitude is proportional to $\langle A|B\rangle\langle B|C\rangle\langle C|A\rangle$, and rotating one polarizer changes the enclosed solid angle and hence the fringe shift. For three linear polarizers equally spaced in azimuth at $0^\circ,60^\circ,120^\circ$, all three states lie on the equator, the circuit is degenerate and encloses a hemisphere, the product is real and negative, so the phase is $\pi$, that is $-\frac12$ of the hemisphere's solid angle. The algebraic reading: the circuit lies on the cone, the curvature $-\frac12$ times the area form is a structure on that cone, the cone is the extremal boundary of the coherence ball, and the transported object is the ray $\vec J$ — the amplitude, not its Stokes vector — which is why the optical holonomy is half the solid angle while the classical spin's is the full one.

## What the Article Does Not Claim

It does not claim quantum mechanics: the state is the classical coherence matrix, the connection lives on the classical ray space and the interference is classical. It does not claim the phase belongs to individual overlaps: it is a property of the closed circuit. It does not claim the criterion is transitive; its failure is the source of the phase. It does not claim the optical holonomy is the full solid angle: it is half, the factor being the double cover, unlike the classical spin's full angle. It does not claim the Stokes parameters, the degree of polarization, the Poincaré sphere or the Jones vector as new: they are standard classical optics, cited as such.

## Five-Sentence Summary

1. The coherence biquaternion carries the Stokes parameters, and its indefinite norm gives the degree of polarization.
2. Its zero-norm cone is the fully polarized states, the Poincaré sphere, and the sector's idempotent sphere.
3. Pancharatnam's in-phase criterion is non-transitive, and the phase of a circuit of three states is the argument of their overlap product.
4. The criterion defines a connection with curvature minus half the area form, so the phase is minus half the enclosed solid angle.
5. Latitude-circle and spherical-triangle checks confirm it, the three-polarizer experiment measures it, and the half factor is the double cover of the amplitude over the Stokes vector.

## One-Sentence Version

Pancharatnam's phase is the holonomy of the in-phase connection on the biquaternion-norm cone of the Hermitian sector — the Poincaré sphere — with curvature half the area form, so the phase around any circuit is minus half the enclosed solid angle.

## What This Simplification Omits

- The plane-wave and Stokes-parameter recap; the explicit polarizer and phase-shifter algebra; the remaining three-polarizer cases; the notation table and further reading; the summary's itemised restatement.

Kept: the claim; the symbol list; the coherence biquaternion, norm and degree of polarization; the cone as Poincaré sphere and idempotent sphere; the criterion and its non-transitivity; the connection, transport and curvature; the latitude-circle and spherical-triangle checks; the experiment with the equally spaced case; the norm reading and the half-versus-full comparison; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the polarization's solid angle, and the projection read is the geometric phase.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
