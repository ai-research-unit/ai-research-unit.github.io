# __The Little Group of a Massive Particle: $\mathrm{SU}(2)$ (simplified)__

----> <a href="../articles_physics/the-little-group-of-a-massive-particle-su2.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A massive particle's little group — the set of Lorentz transformations that leave its momentum alone — is, in the rest frame, the group of real unit quaternions, which is $SU(2)$ exactly and not $SO(3)$, because the group the block works with is already the double cover; its irreducible representations give the spin label $j$ with $2j+1$ states.

## The Load-Bearing Ideas

### 1. The stabiliser of the rest momentum is $SU(2)$

In the rest frame the four-momentum is

$$
\tilde P_{\mathrm{rest}}=m\,e_t,
$$

a real element of the Hermitian slice with zero vector part; its interval is $q_t^{2}-\lvert\vec q\rvert^{2}=m^{2}$, and the corresponding material element $im\,e_t$ has quaternionic norm $\langle\tilde P\rangle_{\natural}=-m^{2}$, the sign being the slice convention and nothing here depending on it. The stabiliser is

$$
G_{\tilde P_{\mathrm{rest}}}=\{\tilde U\in G:\mathrm{Cg}_{\tilde U}(\tilde P_{\mathrm{rest}})=\tilde P_{\mathrm{rest}}\},
$$

and since $e_t$ is the identity of the algebra, $\mathrm{Cg}_{\tilde U}(e_t)=\tilde U\tilde U^{*}$, so the condition is simply $\tilde U\tilde U^{*}=e_t$. The elements satisfying it are exactly the unit-norm quaternions with real components,

$$
G_{\tilde P_{\mathrm{rest}}}=\{\tilde U\in G:\tilde U=\bar{\tilde U}\}\cong SU(2),
$$

the real unit quaternions being the unit three-sphere $S^{3}$, which as a group is $SU(2)$.

The answer is not $SO(3)$ because $G$ (the block's group) *is* the double cover of the Lorentz group, so its compact subgroup is the double cover of the rotation group, $SU(2)$; the map to $SO(3)$ is two-to-one with kernel $\{\pm e_t\}$, both of which fix the rest momentum. This is the general pattern: every little group in the block is the *cover* of the corresponding classical little group, and the cover is the one that carries spinors.

### 2. The spin label

The irreducible unitary representations of $SU(2)$ are labelled by

$$
j\in\{0,\tfrac12,1,\tfrac32,\dots\},\qquad \dim=2j+1,
$$

the label being the eigenvalue of the Casimir $\vec J^{2}=j(j+1)$ (the spin generator being dimensionless) — that is the spin. The Pauli–Lubanski Casimir on the rest frame is $C_2=m^{2}\vec S^{2}$, so the label derived from the little group and the label derived from the Casimir agree identically, which is why the two readings can be used interchangeably.

Each momentum has $2j+1$ states, each labelled by the eigenvalue of $J_z$ along a chosen axis: the fibre over the orbit is $(2j+1)$-dimensional, and the module is the space of sections of that fibre bundle.

| $j$ | dimension | carrier in the algebra |
|---|---|---|
| $0$ | $1$ | the centre $Z=\mathbb{C}e_t$ |
| $\tfrac12$ | $2$ | the Peirce planes $S_\pm$ |
| $1$ | $3$ | the scalar-free part $V$ |

This is the carrier list of the possible spins: the algebra's own modules realise the first three spins of the little group and no more, because the regular module is four-dimensional.

### 3. The Wigner rotation

Choose for each momentum $\tilde P$ a *standard boost* $L_{\tilde P}$ taking the rest momentum to it. For a Lorentz transformation $\Lambda$, define

$$
W(\Lambda,\tilde P)=L_{\Lambda\tilde P}^{-1}\,\Lambda\,L_{\tilde P},
$$

which by construction takes the rest momentum to itself, $W(\Lambda,\tilde P)\tilde P_{\mathrm{rest}}=\tilde P_{\mathrm{rest}}$, so it is an element of the little group: that element is the *Wigner rotation*.

It is a rotation and not a boost by construction, since a transformation mapping a momentum to itself in the rest frame cannot boost — a boost changes the momentum's length's direction in the time-space plane — so the stabiliser is compact. The numerical check with the block's own model confirms it: a random momentum, a random transformation and the standard boost reconstructed from the transformed momentum give a Wigner element that is real, of unit norm and stabilising the rest momentum, to machine precision in every sample; its rotation angle comes out between $0$ and $\pi$, and its quaternion scalar part is $\cos(\theta_{\mathrm{wgn}}/2)$ with $\theta_{\mathrm{wgn}}$ the rotation angle.

What it does: the Wigner rotation is the frame-dependent part of a transformation's effect on a spinning state. A state is defined relative to the standard frame at its momentum; after the transformation the new momentum has its own standard frame, and the two standard frames differ by exactly $W$, so the spin is transported around the orbit by $W$. For a sequence of boosts it is the Thomas–Wigner rotation, and the precession of a spin under acceleration is its physical consequence: the little-group cocycle is the same object as the non-additivity of boosts, seen from the representation side.

### 4. The cocycle identity

For two transformations,

$$
W(\Lambda_2\Lambda_1,\tilde P)=W(\Lambda_2,\Lambda_1\tilde P)\,W(\Lambda_1,\tilde P),
$$

verified numerically in the same model to machine precision. This says the Wigner element is a *cocycle* for the action of the Lorentz group on the orbit, and it is what makes the induced representation a representation: the map $\Lambda\mapsto W(\Lambda,\tilde P)$ is not a homomorphism, but a homomorphism up to the momentum-dependent factor the next transformation absorbs. The naive expectation $W(\Lambda_2\Lambda_1)=W(\Lambda_2)W(\Lambda_1)$ fails because the standard frames at $\tilde P$ and at $\Lambda_1\tilde P$ are different — the same failure that makes boosts non-additive.

The induced representation reads

$$
U(\Lambda)|p,\sigma\rangle=\sum_{\sigma'}D_{\sigma\sigma'}\bigl(W(\Lambda,p)\bigr)|\Lambda p,\sigma'\rangle,
$$

and the cocycle identity is exactly what makes $U(\Lambda_2\Lambda_1)=U(\Lambda_2)U(\Lambda_1)$: the little group's representation $D$ and the cocycle $W$ are the two ingredients, and the group law of the big group holds because the cocycle's defect is absorbed by the fibre's transformation.

$W$ depends on the choice of standard section $L_{\tilde P}$: change the section by a little-group element $k(\tilde P)$ and $W$ changes by a coboundary. So the rotation angle is *not* an invariant of $\Lambda$ — only the cohomology class is — which is why the Thomas–Wigner angle is frame-dependent and why experiments measure it only against a specified frame convention.

### 5. The Wigner angle, and why it is second order

The standard case is a product of two boosts of rapidities $\theta_{\mathrm{rpd},1}$ and $\theta_{\mathrm{rpd},2}$ whose directions make an angle $\theta$: the product is not a boost when $\theta\neq0$, and its little-group part is a rotation about the normal to the two directions, with angle $\theta_{\mathrm{wgn}}$, the Thomas–Wigner angle. For equal small rapidities $\theta_{\mathrm{rpd}}$ and angle $\theta$ between the directions,

$$
\theta_{\mathrm{wgn}}\approx\tfrac12\,\theta_{\mathrm{rpd}}^{2}\sin\theta,
$$

second order in the rapidity; at $\theta_{\mathrm{rpd}}=0.05$ and $\theta=\pi/2$ the measured angle is $1.24948\times10^{-3}$ against $\theta_{\mathrm{rpd}}^{2}/2=1.25\times10^{-3}$, and the ratio tends to one as $\theta_{\mathrm{rpd}}\to0$.

The failure is second order because a single boost is a pure boost, two parallel boosts compose into one boost by additivity of rapidities along one axis, and two non-parallel boosts compose into a boost only up to a rotation; the failure vanishes to first order since the first-order part of the product is the sum of the two generators, again a boost generator, and the rotation appears only in the commutator, which is second order. At large rapidity the angle does not grow without bound: it tends to a value fixed by the geometry, because the product becomes a loxodromic element whose rotation part is bounded — which is why the effect is measured in atomic fine structure and in the precession of orbiting gyroscopes rather than in high-energy collisions. The angle is the difference between "boost then rotate" and "rotate then boost", so measuring the Thomas precession measures the non-commutativity of the boost generators, that is the structure constant of the bracket table, and not any dynamical quantity — which is why it is present for a free particle with no forces acting on its spin.

### 6. The fibre and the two-to-one cover

A state of the massive module is a section of the fibre bundle whose fibre over $\tilde P$ is the spin-$j$ module $V_j$; in the rest frame's trivialisation a state is a vector $v\in V_j$, and a general state is $(v,\tilde P)$ modulo the little group's action. Under a Lorentz transformation

$$
(v,\tilde P)\longmapsto\bigl(D(W(\Lambda,\tilde P))\,v,\ \Lambda\tilde P\bigr),
$$

so the fibre's transformation is not $\Lambda$'s action on $V_j$ — that action does not exist, since $V_j$ is a representation of the little group and not of the whole Lorentz group — it is $W$'s action, and the Wigner rotation is what makes the statement consistent. $D(W)$ is unitary because $W$ lies in the compact group $SU(2)$, so the fibre's inner product is preserved by every transformation: that is why the massive module is unitary even though the finite-dimensional Lorentz representations are not — the fibre only ever sees the compact part.

The kernel $\{\pm e_t\}$ acts trivially on momentum — both elements fix every momentum — and on the spin-$j$ fibre it acts as $(-1)^{2j}$, so the little group's action on states is two-to-one for half-integer spin and one-to-one for integer spin. A rotation by $2\pi$ is the element $-e_t$: on a spin-$\tfrac12$ state it gives $-1$, on a spin-$1$ state $+1$; so a spinor state is not a function on the rotation group but a section of a nontrivial bundle over it, and the sign is observable in interference, not in probabilities. The sign flip is measurable when two paths in the rotation group are compared, one returning by $2\pi$ and one by $4\pi$: the two give amplitudes of opposite sign and the interference pattern differs — the neutron interferometry experiment, and the physical verification that the little group is $SU(2)$ and not $SO(3)$. The block uses $SU(2)$ throughout, and its two-to-one relation to the rotation group is the same one the whole Lorentz group's cover has: there is one cover, not two, and the little group's is its restriction.

## What the Article Does Not Claim

- The little group is not $SO(3)$: the block's group is already the double cover, and a reader expecting $SO(3)$ has forgotten which group is in use.
- The Wigner angle is not an invariant of the transformation: it depends on the standard section, only the cohomology class being invariant.
- The Wigner element is not a homomorphism of the Lorentz group; it is a cocycle.
- The algebra's own modules realise only the first three spins, because the regular module is four-dimensional.

## Five-Sentence Summary

1. The rest momentum is $m\,e_t$, its stabiliser is the set of unit-norm biquaternions with real components, and that set is $SU(2)$ exactly, because the block's group is the double cover of the Lorentz group.
2. The irreducible representations of that little group give the spin label $j$ with $2j+1$ states, in agreement with the Pauli–Lubanski Casimir $C_2=m^{2}\vec S^{2}$.
3. A general transformation produces the Wigner rotation $W=L_{\Lambda p}^{-1}\Lambda L_p$ in the little group, verified numerically to be a real unit-norm rotation fixing the rest momentum.
4. $W$ satisfies the cocycle identity $W(\Lambda_2\Lambda_1)=W(\Lambda_2,\Lambda_1p)W(\Lambda_1)$, and that identity is what makes the induced representation a representation and what makes the Thomas–Wigner angle frame-dependent.
5. The kernel $\{\pm e_t\}$ acts as $(-1)^{2j}$, so half-integer-spin states are two-valued and the sign is observable in interference.

## One-Sentence Version

The massive little group is $SU(2)$ because the block already works with the double cover, its representations give the spin $j$ with $2j+1$ states, and the Wigner rotation that transports the spin around the orbit is a cocycle whose defect is exactly the non-additivity of boosts.

## What This Simplification Omits

- The cross-references to the Wigner-classification, null-little-group, cover and two-boost articles, the detailed numerical-verification prose, and the Summary of Notation and Further Reading.

Kept: $\tilde P_{\mathrm{rest}}=m\,e_t$ with the interval and the norm $\langle\tilde P\rangle_{\natural}=-m^{2}$; the stabiliser definition with $\mathrm{Cg}_{\tilde U}$; the reduction to $\tilde U\tilde U^{*}=e_t$; the real-unit-quaternion identification with $S^{3}$; the $SO(3)$ discussion with the kernel $\{\pm e_t\}$ and the general pattern; the $j$ range, $\dim=2j+1$, $\vec J^{2}=j(j+1)$; the $C_2=m^{2}\vec S^{2}$ agreement; the $2j+1$ counting with $J_z$; the three-row carrier table with $Z=\mathbb{C}e_t$, $S_\pm$, $V$ and the four-dimensional regular module; the standard boost and $W=L_{\Lambda p}^{-1}\Lambda L_p$ with the stabilisation property; the machine-precision numerical check, the angle range $0$ to $\pi$ and $\cos(\theta_{\mathrm{wgn}}/2)$; the rotation-not-boost argument; the transported-frame reading and the Thomas–Wigner identification; the cocycle identity with its numerical verification, the non-homomorphism and the standard-frame explanation; the induced representation with $D_{\sigma\sigma'}$; the coboundary and frame-dependence of the angle; the two-boost case with the rotation about the normal; $\tfrac12\theta_{\mathrm{rpd}}^{2}\sin\theta$, $0.05$, $\pi/2$, $1.24948\times10^{-3}$ and $1.25\times10^{-3}$; the second-order commutator argument; the large-rapidity bound and the loxodromic remark; the measure-the-structure-constant reading and the free-particle remark; the fibre bundle, $(v,\tilde P)$ and $D(W)$ unitarity; the $(-1)^{2j}$ kernel action, the $2\pi$ versus $4\pi$ comparison and neutron interferometry; the one-cover statement; and all four disclaimers.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
