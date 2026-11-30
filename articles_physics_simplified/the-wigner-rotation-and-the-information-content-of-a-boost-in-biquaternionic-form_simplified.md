# __The Wigner Rotation and the Information Content of a Boost in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-wigner-rotation-and-the-information-content-of-a-boost-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A boost is the Hermitian unit-norm rotor $\tilde U_{\Psi,\mathrm b}=\cosh(\theta_{\mathrm{rpd}}/2)e_t+i\sinh(\theta_{\mathrm{rpd}}/2)\vec u_{\mathrm b}$ (rapidity $\theta_{\mathrm{rpd}}$, direction $\vec u_{\mathrm b}$); the product of two boosts is unit-norm but not Hermitian, and the Cartan decomposition $\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}=\tilde U_{\Psi,\mathrm b}\tilde U_{\mathrm{Wig}}$ splits off a compact factor $\tilde U_{\mathrm{Wig}}\in SU(2)$ — the Wigner rotation — which is a one-cocycle, acts as a momentum-controlled rotation on a spin, and leaves a path-dependent holonomy that is the curvature of the boost parameter space.

## The Load-Bearing Ideas

### 1. The boost acts transparently on four-vectors and not on spinors

On the material sector the boost acts by congruence, $\tilde Q\mapsto\tilde U_{\Psi,\mathrm b}\tilde Q\tilde U_{\Psi,\mathrm b}^{*}$, and since $\langle\tilde U_{\Psi,\mathrm b}\tilde Q\tilde U_{\Psi,\mathrm b}^{*}\rangle_{\natural}=\langle\tilde U_{\Psi,\mathrm b}\rangle_{\natural}\langle\tilde Q\rangle_{\natural}\langle\tilde U_{\Psi,\mathrm b}^{*}\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$, the interval, the mass shell and the light cone are all invariant. On the informational sector it acts on the spinor by left multiplication, and that action is not $*$-unitary ($\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}=e_t$ fails for a boost), so the spinor norm is scaled:

$$
\langle\tilde U_{\Psi,\mathrm b}\zeta|\tilde U_{\Psi,\mathrm b}\zeta\rangle=\langle\zeta|\zeta\rangle+i\sinh\theta_{\mathrm{rpd}}\,\langle\zeta|\vec u_{\mathrm b}|\zeta\rangle .
$$

So a boost preserves four-vector norms and has a non-trivial, norm-changing action on spinors; the physically $*$-unitary spin operation is neither of these but the little-group part extracted next. The algebraic reason is the third Lie bracket: the rotation generators $\frac12\vec e_{\imath}$ close among themselves, the boosts $\frac12 i\vec e_{\imath}$ transform as a representation of them, but $[\frac12 i\vec e_j,\frac12 i\vec e_{\imath}]=-\epsilon_{j\imath l}\frac12\vec e_l$ — the commutator of two boosts is a rotation, so the boosts do not close.

### 2. The Wigner rotation is the compact part of a composed boost

Two boost rotors compose to a unit-norm rotor (the norm is multiplicative) which is Hermitian only when the boost directions commute, so in general it is not a boost; the deviation from Hermiticity is a deviation from pure boosting, and the Cartan decomposition converts it into a rotation:

$$
\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}=\tilde U_{\Psi,\mathrm b}\tilde U_{\mathrm{Wig}},\qquad \tilde U_{\mathrm{Wig}}=\tilde U_{\tilde V_{\Phi}}\,\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}\in SU(2),
$$

where $\tilde U_{\tilde V_\Phi}$ is the standard boost carrying the net four-velocity $\tilde V_\Phi$ back to rest, so that $\tilde U_{\mathrm{Wig}}(ic\,e_t)\tilde U_{\mathrm{Wig}}^{*}=ic\,e_t$ places it in the stabiliser, and being unit-norm it is a unit real quaternion $\cos\frac{\theta_{\mathrm{wgn}}}{2}e_t+\sin\frac{\theta_{\mathrm{wgn}}}{2}\vec u_{\mathrm r}$. The correction is unique: any other choice differs by a little-group element already included. Worked: a boost along $x$ of rapidity $1$ followed by one along $y$ of rapidity $0.5$ gives $\tilde U_{\mathrm{Wig}}=0.99366\,e_t+0.11246\,\vec e_z$, $\theta_{\mathrm{wgn}}=12.9146^{\circ}$ about $\vec u_z$ — a compact, $*$-unitary, determinant-one rotation, the only part of the composed boost that acts on the spin as a quantum operation. The BCH defect is its infinitesimal form: $\operatorname{Log}(e^{\tilde H_2}e^{\tilde H_1})=\tilde H_2+\tilde H_1+\frac12[\tilde H_2,\tilde H_1]+\cdots$ with $\frac12[\tilde H_2,\tilde H_1]=\frac{\theta_{\mathrm{rpd},1}\theta_{\mathrm{rpd},2}}{4}\vec u_1\times\vec u_2$, giving $\theta_{\mathrm{wgn}}\simeq\frac{\theta_{\mathrm{rpd},1}\theta_{\mathrm{rpd},2}}{2}\sin\xi_{\mathrm{pot}}$ ($\xi_{\mathrm{pot}}$ the angle between the directions) — $14.32^{\circ}$ against the exact $12.9146^{\circ}$, the ratio $0.90$ at these rapidities and $0.99996$ at $(0.02,0.01)$, so the defect is the first term of a series and not the exact angle.

### 3. It is a one-cocycle, not a representation

The rotation of a composition obeys

$$
\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1},\tilde V_\Phi)=\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2},\tilde U_{\Psi,\mathrm b,1}\tilde V_\Phi)\,\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,1},\tilde V_\Phi),
$$

a one-cocycle condition, immediate from the definition because the trial element $\tilde U_{\tilde V_{\Phi,2}}$ cancels between the two factors. Its content is that the Wigner rotation is not a homomorphism from the group to $SU(2)$ — the intermediate momentum argument twists it — so the little-group structure of a relativistic particle is a bundle and not a direct product: the spin is attached to the momentum, and moving the base point changes the identification of the fibres. This is the source of the momentum dependence, and therefore of every frame-dependent effect; a homomorphism would be momentum-independent and no boost could correlate spin with momentum.

### 4. A boost is a controlled rotation

On a superposition,

$$
\sum_i\sqrt{w_i}\,\lvert p_i\rangle\otimes\lvert\xi_i\rangle\ \longmapsto\ \sum_i\sqrt{w_i}\,\lvert p_{i,2}\rangle\otimes\bigl(\tilde U_{\mathrm{Wig},i}\lvert\xi_i\rangle\bigr),\qquad \tilde U_{\mathrm{Wig},i}=\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b},\tilde V_{\Phi,i}),
$$

a controlled $*$-unitary with momentum as control and spin as target; tracing the momentum leaves the mixed-$*$-unitary channel $\tilde{Ϛ}_\Psi\mapsto\sum_iw_i\tilde U_{\mathrm{Wig},i}\tilde{Ϛ}_\Psi\tilde U_{\mathrm{Wig},i}^{*}$ with the branch rotations as Kraus operators. The controlled form is forced, not convenient: a factorisation $\tilde U_{\Psi,\mathrm b}=\tilde V_{\Phi,\mathrm{mom}}\otimes\tilde u_{\mathrm r}$ would make the spin operation momentum-independent, the cocycle a homomorphism, and would contradict the bracket $[\frac12 i\vec e_j,\frac12 i\vec e_{\imath}]=-\epsilon_{j\imath l}\frac12\vec e_l$ — two boosts would have to compose to a boost with no rotation. The Wigner rotation is exactly the obstruction to that factorisation, and this is why a boost can change spin entanglement while remaining globally $*$-unitary.

### 5. The information a boost carries is the pair (angle, axis)

For a particle of rapidity $\xi=\mathrm{atanh}(v/c)$ at angle $\theta$ to the boost axis the Wigner angle vanishes at $\theta=0,\pi$ and is largest transversally, where

$$
\tan\theta_{\mathrm{wgn}}=\frac{\sinh\theta_{\mathrm{rpd}}\sinh\xi}{\cosh\theta_{\mathrm{rpd}}+\cosh\xi},
$$

giving for a particle of speed $0.5c$ at transverse momentum, with dephasing factor $\cos\theta_{\mathrm{wgn}}$ and imprinted entropy $h((1+\cos\theta_{\mathrm{wgn}})/2)$ ($h$ the binary entropy):

| $\theta_{\mathrm{rpd}}$ | $\theta_{\mathrm{wgn}}$ | $\cos\theta_{\mathrm{wgn}}$ | $h((1+\cos\theta_{\mathrm{wgn}})/2)$ |
|---|---|---|---|
| $0.25$ | $3.81681^{\circ}$ | $0.997782$ | $0.012486$ |
| $0.50$ | $7.50939^{\circ}$ | $0.991423$ | $0.039902$ |
| $1.00$ | $14.11732^{\circ}$ | $0.969798$ | $0.112969$ |
| $1.50$ | $19.31699^{\circ}$ | $0.943703$ | $0.185020$ |
| $2.00$ | $23.06780^{\circ}$ | $0.920042$ | $0.242196$ |
| $3.00$ | $27.26584^{\circ}$ | $0.888891$ | $0.309540$ |

The angle grows with the rapidity and saturates: for large $\theta_{\mathrm{rpd}}$ at fixed $\xi$, $\tan\theta_{\mathrm{wgn}}\to\sinh\xi$, so the angle tends to $\arctan(\sinh\xi)$ and the dephasing factor to $1/\cosh\xi=\sqrt{1-v^{2}/c^{2}}$, the entropy approaching one bit only as $\xi\to\infty$; for $v=0.5c$ the saturating angle is $30^{\circ}$, the factor $0.8660$ and the entropy $0.3546$. For small rapidities $\theta_{\mathrm{wgn}}\approx\frac12\theta_{\mathrm{rpd}}\xi\sin\theta$ — second order in the velocities. A boost has three parameters while its rotation, the axis being perpendicular to both directions, is summarised by the single angle: the map to rotations is not injective, and a spin collinear with the boost conveys no information about it at all, up to phase. Even the distinguishability is weak: for qubits the trace distance between two dephased transverse states is $\frac12\lvert\cos\theta_{\mathrm{wgn},1}-\cos\theta_{\mathrm{wgn},2}\rvert$, so rapidities $1$ and $1.5$ give $\frac12(0.969798-0.943703)=0.013048$ and rapidities $0.5$ and $2$ give $\frac12(0.991423-0.920042)=0.035691$ — a boost is far more efficiently read from momentum than from spin. Four notions of information content are kept apart: the parameter information (a point of three-dimensional hyperbolic space), the channel information (the set of states the boost can produce), the correlation information (the entropy of the reduced spin, at most one bit per qubit per boost), and the holonomy information of the next idea.

### 6. A closed loop of boosts leaves a rotation — the curvature

Take the rest frame by a boost along $x$ of rapidity $a$, then along $y$ of rapidity $b$, then back to rest by the standard boost carrying the result to zero: the four-velocity returns, so the product fixes $ic\,e_t$ and, being unit-norm, lies in $SU(2)$ — the path leaves a pure rotation about the normal to the loop. Four loops: $(a,b)=(0.5,0.5)$ gives $6.86557^{\circ}$, $(1.0,0.5)$ gives $12.91464^{\circ}$, $(1.0,1.0)$ gives $24.10915^{\circ}$ and $(1.5,1.0)$ gives $32.71532^{\circ}$, all about $\vec u_z$, with rotors $0.99821e_t+0.05988\vec e_z$, $0.99366e_t+0.11246\vec e_z$, $0.97795e_t+0.20884\vec e_z$ and $0.95952e_t+0.28163\vec e_z$; the entry $(1,0.5)$ is the same rotation as the worked composition, as it must be. For small rapidities $\theta_{\mathrm{wgn}}\simeq\frac12ab$, and $\frac12ab$ is exactly the area enclosed by the loop in velocity space — the curvature integral, the discrete Gauss–Bonnet for the boost connection — confirmed numerically by $\theta_{\mathrm{wgn}}/(ab)=0.499792$ at $a=b=0.05$, drifting through $0.497921$ at $(0.2,0.1)$ to $0.492514$ at $(0.3,0.3)$. The holonomy is path-dependent — same endpoints, different shape, different rotation — which is the defining property of a curvature. Thomas precession is its rate form, $\frac{d\vec\Omega_{\mathrm{T}}}{dr'_t}=-\frac{\gamma-1}{v^{2}}\vec v\times\frac{d\vec v}{dr'_t}$ with $\vec\omega_{\mathrm{T}}=c\,\frac{d\vec\Omega_{\mathrm{T}}}{dr'_t}$ (angular velocity $c$ times the twist because the clock is the length $r'_t=c\,t'$). Two observers following different paths between the same frames and each keeping a gyroscope will disagree about a spin's orientation by the accumulated rotation — not an error and not an artefact, but the curvature of the boost parameter space: the frame label does not determine the spin frame. In the two sectors, the boost generator is a pure element $i\vec e_{\imath}$ of the informational sector, while the rotation it leaves is a pure element of the material sector — an informational generator whose observable residue is a material rotation, delivered by the bracket rather than by a homomorphism.

## What the Article Does Not Claim

- The reconstruction is exact and kinematic: it says a product of two boosts is a boost times a compact factor and identifies the factor; it does not say the factor is a precession in time — Thomas precession is the time integral along an accelerated path and needs the acceleration and the dynamics.
- The BCH defect is not the exact angle: it is the first term of a series (the two agree to first order in the rapidities and not beyond).
- A boost cannot increase the total information of a closed system; it redistributes it between spin and momentum, and the reduced spin loses purity exactly to the extent that correlation is created.
- The frame change is free but not costless: the spin state is not frame-independent, and the price is the Wigner rotation.
- The information a boost carries about itself is the pair (angle, axis) — the same data as the rotation — and a spin collinear with the boost carries none of it.

## Five-Sentence Summary

1. A boost is a Hermitian unit-norm rotor that preserves the biquaternion norm on four-vectors by congruence but scales the spinor norm by $i\sinh\theta_{\mathrm{rpd}}\langle\zeta|\vec u_{\mathrm b}|\zeta\rangle$, because the commutator of two boosts is a rotation.
2. Two boosts compose to a unit-norm rotor that is not Hermitian, and the Cartan decomposition $\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}=\tilde U_{\Psi,\mathrm b}\tilde U_{\mathrm{Wig}}$ extracts a compact Wigner rotation — $0.99366e_t+0.11246\vec e_z$, $12.9146^{\circ}$, for rapidities $1$ along $x$ and $0.5$ along $y$.
3. That rotation is a one-cocycle twisted by the momentum rather than a homomorphism, which is why a boost acts as a momentum-controlled rotation $\sum_i\lvert p_{i,2}\rangle\langle p_i\rvert\otimes\tilde U_{\mathrm{Wig},i}$ and can entangle spin with momentum.
4. The information a boost carries is the pair (angle, axis), with $\tan\theta_{\mathrm{wgn}}=\sinh\theta_{\mathrm{rpd}}\sinh\xi/(\cosh\theta_{\mathrm{rpd}}+\cosh\xi)$ saturating at $\arctan(\sinh\xi)$ — $30^{\circ}$ and entropy $0.3546$ for $v=0.5c$ — and read from a spin only weakly, with trace distances $0.013048$ and $0.035691$.
5. A closed loop of boosts returns the frame but not the spin, leaving a rotation about the loop's normal whose angle is the enclosed area, $\theta_{\mathrm{wgn}}\simeq\frac12ab$ — the curvature of the boost connection, whose rate form is Thomas precession.

## One-Sentence Version

A boost is an informational generator whose product with another boost leaves a compact, momentum-twisted rotation — a cocycle, an obstruction to factorising into a momentum operation times a spin operation, and a curvature whose integral around a closed loop of boosts is the area the loop encloses.

## What This Simplification Omits

- The list of six companion articles, the summary of notation, the Hamilton-word and amplitude discussion of the boost exponential, the detailed derivation of the cocycle beyond the cancellation argument, the discussion of the four notions of information in full, the closing section on the two sectors beyond one clause, the summary, and the further reading.

Kept: the two Lie brackets and the non-closure, the rotor form and both actions with the norm-scaling formula; the composition, non-Hermiticity, Cartan factorisation, uniqueness, worked example, BCH defect with both figures and the ratio checks, and the kinematic boundary; the cocycle condition with its cancellation and bundle reading; the controlled form with the Kraus channel and the factorisation forbidden by the bracket; the transverse-angle formula, the full six-row table, the saturation figures, the small-rapidity law, the non-injectivity, the two trace distances and the four notions of information; the loop construction with all four rows and rotors, the area law with its three ratios, path dependence, the Thomas precession formulas and the two-observer reading; and all five disclaimers.
