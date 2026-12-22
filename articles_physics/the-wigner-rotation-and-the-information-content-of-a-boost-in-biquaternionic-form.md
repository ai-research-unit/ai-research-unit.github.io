# __The Wigner Rotation and the Information Content of a Boost in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-wigner-rotation-and-the-information-content-of-a-boost-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A boost is the elementary operation that changes the frame of a relativistic system, and in the biquaternion framework it is a single element of the algebra: a Hermitian unit-norm biquaternion. Its action on the material sector is a congruence and is completely transparent — a four-vector is carried to a four-vector by a linear map that preserves the biquaternion norm. Its action on the informational sector is not transparent, and it is not a pure rotation: the left action on the spinor is non-$*$-unitary, and the little-group part of it depends on the momentum. The residue of that momentum dependence is the **Wigner rotation**, and the purpose of this article is to reconstruct it from the algebra and to ask what information a boost carries. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

The question has three layers, and the article treats them in order. First, there is the algebraic layer: a product of two unit-norm rotors is again a unit-norm rotor, a product of two Hermitian ones is not Hermitian, and the mismatch is a rotation in the compact subgroup. The Wigner rotation is that mismatch, and it is a **one-cocycle** on the little-group bundle. Second, there is the operational layer: on a state with momentum superposition a boost acts as a **controlled rotation**, rotating the spin by an amount that depends on the momentum branch, and this is the precise sense in which a boost is an entangling gate between spin and momentum rather than a spin operation. Third, there is the information layer: what a boost carries is a rotation, its parameters are compressed from three to three but its action on a single spin is a two-parameter rotation, the information it can move from momentum to spin is bounded by the entropy of the induced channel, and a **closed loop** of boosts that returns the four-velocity to its starting value need not return the spin — it leaves a rotation whose angle is a curvature of the boost parameter space.

The findings are stated in advance.

1. **The Wigner rotation is the compact part of a composed boost.** For unit-norm boost rotors $\tilde U_{\Psi,\mathrm b,1},\tilde U_{\Psi,\mathrm b,2}$ the product $\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}$ is again unit-norm, but it is Hermitian only when the two boost directions commute; in general it factors as $\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1} = \tilde U_{\Psi,\mathrm b}\tilde U_{\mathrm{Wig}}$ with $\tilde U_{\mathrm{Wig}}$ a unit real quaternion, i.e. a rotation.
2. **It is a cocycle.** The Wigner rotation satisfies $\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi}) = \tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2},\tilde U_{\Psi,\mathrm b,1}\tilde{V}_{\Phi})\,\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi})$, the cocycle condition of a little-group bundle; a boost is a connection on that bundle and the rotation is its parallel transport.
3. **A boost is a controlled rotation.** On a momentum superposition the boost acts as $\sum_{\imath}v_{p_{i,2}}v_{p_i}^{\dagger}\otimes\tilde U_{\mathrm{Wig},i}$, a momentum-controlled $*$-unitary on the spin; it cannot be written as a momentum operation times a momentum-independent spin operation, and this is exactly why it can change spin entanglement while remaining globally $*$-unitary.
4. **The information content is a rotation angle.** Everything a boost can do to a spin is summarised by the pair (angle, axis) of its Wigner rotation; the angle vanishes for collinear boosts and is maximal for transverse ones, and the entropy it can imprint on a transverse spin is $h((1+\cos\theta_{\mathrm{wgn}})/2)$.
5. **A closed loop of boosts leaves a rotation.** The product of boosts around a closed path in velocity space is a pure rotation about the normal to the path, with an angle that grows with the area; this is the Thomas–Wigner holonomy, the curvature of the boost connection, and the relativistic content of Thomas precession.

The notation is that of the foundational articles: $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, quaternion units $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$ and $\vec e_x\vec e_y = \vec e_z$, central scalar $i$, reduction $2\,\mathrm{Sc}(\tilde{Q})$ (the trace of the matrix image), biquaternion norm $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$, Hermitian sector $\mathbb{B}_{\Psi}$, anti-Hermitian sector $\mathbb{B}_{\Phi}$, and the matrix model $\mathsf M_2$ with $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, $i\mapsto iI_2$. The state and trace conventions are those of [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); the channel and entropy conventions are those of the mathematics corpus ([Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](../articles_maths/biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html), [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](../articles_maths/biquaternion-information-theory-states-entropy-and-relative-entropy.html)); the binary entropy $h$ and the entropy inequality below are those of that article, and this article does not redefine them. The boost rotor is
$$
\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b} = \exp((\theta_{\mathrm{rap}}/2)\,i\vec u_{\mathrm b}), \qquad \langle\tilde U_{\Psi,\mathrm b}\rangle_{\natural} = 1 ,
$$
with $\theta_{\mathrm{rap}}$ the rapidity and $\vec u_{\mathrm b}$ the boost direction; the four-velocity of a particle boosted from rest is $\tilde{V}_{\Phi} = ic\,\tilde U_{\Psi,\mathrm b}^{-1}\tilde U_{\Psi,\mathrm b}^{-1{}^{*}}$. The Wigner rotation is $\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b},\tilde{V}_{\Phi}) = \tilde U_{\tilde{V}_{\Phi,2}}\tilde U_{\Psi,\mathrm b}\tilde U_{\tilde{V}_{\Phi}}^{-1}\in SU(2)$ with $\tilde{V}_{\Phi,2} = \tilde U_{\Psi,\mathrm b}\tilde{V}_{\Phi}\tilde U_{\Psi,\mathrm b}^{*}$.

The companion articles supply the pieces:
- Companion article *The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction, and Frame Dependence*, for the little group, the Wigner rotation, and the two actions of the unit-norm group.
- Companion article *The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction, and Frame Dependence*, for the channel induced by a boost on a momentum superposition.
- Companion article *Exercise: Boosting a Four-Velocity and Rapidity Composition*, for the composition of boosts and the frame four-velocity.
- Companion article *Exercise: The Thomas Precession*, for the precession of a spin in an accelerated frame.
- Companion article *Four-Vectors and the Interval*, for four-vectors and the biquaternion norm.
- Companion article *The Lorentz Group in Biquaternionic Form: Structure and Representations*, for the Cartan decomposition and the subgroups.

## The Boost and Its Rotor

### The generator and the Cartan decomposition

The Lorentz algebra is spanned by the pure elements $\tfrac12\vec e_{\imath}\in\mathbb{B}_{\Phi,0}$ and $\tfrac12 i \vec e_{\imath}\in\mathbb{B}_{\Psi,0}$: the first are the rotation generators, the second the boost generators. With $\epsilon_{j\imath l}$ the Levi-Civita symbol ($\vec e_x\vec e_y=\vec e_z$), the brackets are
$$
[\tfrac12\vec e_j,\tfrac12\vec e_{\imath}] = \epsilon_{j\imath l}\,\tfrac12\vec e_l, \qquad
[\tfrac12\vec e_j,\tfrac12 i\vec e_{\imath}] = \epsilon_{j\imath l}\,\tfrac12 i\vec e_l, \qquad
[\tfrac12 i\vec e_j,\tfrac12 i\vec e_{\imath}] = -\epsilon_{j\imath l}\,\tfrac12\vec e_l .
$$
The first bracket closes the rotation subalgebra, the second says that the boosts form a representation of the rotations, and the third — the decisive one — says that the **boosts do not close**: the commutator of two boosts is a rotation. This is the algebraic origin of everything that follows. A boost is the exponential of the pure element $\tfrac12 i\vec u_{\mathrm b}$ along its unit direction,
$$
\tilde U_{\Psi,\mathrm b} = \exp\!\bigl(\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}\cdot i\mathbf{e}/2\bigr)
= \cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b} ,
$$
which is Hermitian because $(\tfrac12 i\vec u_{\mathrm b})^2=+\tfrac14 e_t$, so the exponential is the hyperbolic sum written, not a phase. The set of pure boosts is therefore the exponential of a three-dimensional real subspace of Hermitian generators, and it is a symmetric space rather than a group: the product of two boosts is a boost times a rotation, by the third bracket. The correction is the BCH defect of the four-factor word, computed in *The Exponential Word and Its Boundary*: the formal exponents do not add, and the difference is the rotation.

The Cartan decomposition reflects the same fact at the group level,
$$
SL(2,\mathbb{C}) = SU(2)\cdot\exp\bigl(\{i\vec a\cdot\mathbf{e} : \vec a\in\mathbb{R}^3\}\bigr),
$$
every unit-norm rotor being uniquely the product of a compact factor (a unit real quaternion) and a pure boost. The boost is the non-compact factor, and the informational sector of the structural companion is exactly its generator space.

### The two actions, and the non-unitarity of the spinor action

A boost acts on the two sectors differently. On the material sector it acts by congruence,
$$
\tilde{Q}\ \longmapsto\ \tilde U_{\Psi,\mathrm b}\tilde{Q}\tilde U_{\Psi,\mathrm b}^{*} , \qquad \tilde{Q}\in\mathbb{B}_{\Phi} ,
$$
which preserves the biquaternion norm because $\langle\tilde U_{\Psi,\mathrm b}\tilde{Q}\tilde U_{\Psi,\mathrm b}^{*}\rangle_{\natural} = \langle\tilde U_{\Psi,\mathrm b}\rangle_{\natural}\langle\tilde{Q}\rangle_{\natural}\langle\tilde U_{\Psi,\mathrm b}^{*}\rangle_{\natural} = \langle\tilde{Q}\rangle_{\natural}$: the interval, the mass shell, and the light cone are all invariant. On the informational sector it acts on the spinor by left multiplication, and that action is not $*$-unitary: $\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b} = e_t$ fails for a boost, so the spinor norm is scaled,
$$
\langle\tilde U_{\Psi,\mathrm b}\zeta,\tilde U_{\Psi,\mathrm b}\zeta\rangle = \langle\zeta,\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}\zeta\rangle = \langle\zeta,\zeta\rangle + i\sinh\theta_{\mathrm{rap}}\,\langle\zeta,\vec u_{\mathrm b}\zeta\rangle .
$$
A boost therefore has a norm-preserving action on four-vectors and a non-trivial, non-$*$-unitary action on spinors. The physically $*$-unitary spin operation is neither of these; it is the little-group part extracted below.

## The Wigner Rotation Reconstructed

### The composition of two boosts

Let $\tilde U_{\Psi,\mathrm b,1}$ and $\tilde U_{\Psi,\mathrm b,2}$ be two boost rotors with non-collinear directions. Their product $\tilde U_{\mathrm{lor}} = \tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}$ is unit-norm, $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = 1$, because the biquaternion norm is multiplicative; but it is not Hermitian,
$$
\tilde U_{\mathrm{lor}}{}^{*} = \tilde U_{\Psi,\mathrm b,1}^{*}\tilde U_{\Psi,\mathrm b,2}^{*} = \tilde U_{\Psi,\mathrm b,1}\tilde U_{\Psi,\mathrm b,2} \neq \tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1} \quad\text{unless } [\tilde U_{\Psi,\mathrm b,1},\tilde U_{\Psi,\mathrm b,2}] = 0 .
$$
The product of two boosts is therefore not a boost, and the deviation from Hermiticity is a deviation from pure boosting. The Cartan decomposition turns that deviation into a rotation: write
$$
\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1} = \tilde U_{\Psi,\mathrm b}\,\tilde U_{\mathrm{Wig}},
$$
with $\tilde U_{\Psi,\mathrm b}$ a pure boost and $\tilde U_{\mathrm{Wig}}$ a compact factor. The compact factor is found by removing the boost part, and the boost part is fixed by the net four-velocity: if $\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}$ carries the rest four-velocity to $\tilde{V}_{\Phi}$, then the standard boost $\tilde U_{\tilde{V}_{\Phi}}$ carries $\tilde{V}_{\Phi}$ back to rest, and
$$
\tilde U_{\mathrm{Wig}} = \tilde U_{\tilde{V}_{\Phi}}\,\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}
$$
satisfies $\tilde U_{\mathrm{Wig}}(i\,e_t)\tilde U_{\mathrm{Wig}}^{*} = i\,e_t$, hence lies in the stabilizer; being unit-norm it is a unit real quaternion,
$$
\tilde U_{\mathrm{Wig}}\in SU(2), \qquad \tilde U_{\mathrm{Wig}} = \cos\frac{\theta_{\mathrm{wgn}}}{2}e_t + \sin\frac{\theta_{\mathrm{wgn}}}{2}\vec u_{\mathrm r} .
$$
This is the Wigner rotation, and it is the **unique** correction in the decomposition: any other choice differs by a little-group element that is already included in $\tilde U_{\mathrm{Wig}}$.

**A worked composition.** Take $\tilde U_{\Psi,\mathrm b,1}$ a boost along $x$ with rapidity $1$ and $\tilde U_{\Psi,\mathrm b,2}$ a boost along $y$ with rapidity $0.5$. Their product factors as a pure boost to the net four-velocity times the rotation
$$
\tilde U_{\mathrm{Wig}} = 0.99366\,e_t + 0.11246\,\vec e_z ,
\qquad \theta_{\mathrm{wgn}} = 12.9146^\circ , \qquad \vec u_{\mathrm r} = \vec u_z ,
$$
a rotation about the axis normal to the plane of the two boost directions, by an angle that grows with both rapidities. The rotation is compact, $*$-unitary, and has determinant one: it is the same kind of object as an ordinary spatial rotation, and it is the only part of the composed boost that acts on the spin as a quantum operation.

**The boundary.** The reconstruction is exact and kinematic. It says that a product of two boosts is a boost times a compact factor, and it identifies the factor. It does not say that the factor is a precession in time. Thomas precession is the time integral of that factor along an accelerated path, and it needs the acceleration and the dynamics (*Thomas Precession as a Biquaternion Rotor Effect*). The algebra supplies the decomposition and the angle at each step. The orbit supplies the rate.

### The Hamilton Angle and the BCH Defect

Each boost is a Hamilton word of a degenerate kind. On the Hermitian axis $\vec U=i\vec u_{\mathrm b}$, which satisfies $\vec U^{2}=e_t$, the rotor is

$$
\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=\exp\!\Big(\frac{\theta_{\mathrm{rap}}}{2}i\vec u_{\mathrm b}\Big)
=\varrho\,e^{i\theta_{\mathrm{pha}}}\,e^{\vec U\Theta},
\qquad
\varrho\,e^{i\theta_{\mathrm{pha}}}=e_t,\quad \Theta=\frac{\theta_{\mathrm{rap}}}{2}\in\mathbb{R},
$$

and on the real axis $\vec u_{\mathrm b}$ the same element reads $\Theta=i\theta_{\mathrm{rap}}/2$. The angle is real on the Hermitian axis and imaginary on the real one; the element is the same, and the pair $(\vec U,\Theta)$ is not. The invariant content is the exponent $i\theta_{\mathrm{rap}}\vec u_{\mathrm b}/2$.
The last expression is the reason the word *amplitude* needs care here. On the Hermitian axis $\vec U^{2}=+e_t$, so

$$
\exp\Big(\frac{\theta_{\mathrm{rap}}}{2}i\vec u_{\mathrm b}\Big)=\cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t+\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec U,
$$

a real scalar part that grows with $\theta_{\mathrm{rap}}$ and a real bivector part. The scalar part is not one, so the factor is not a phase of unit modulus; calling it $\varrho\,e^{i\theta_{\mathrm{pha}}} e^{\vec U\Theta}$ with $\varrho\,e^{i\theta_{\mathrm{pha}}}=e_t$ names the scale of the axis and hides the growth in the scalar coordinate, which is $\cosh(\theta_{\mathrm{rap}}/2)$.

**The defect.** The product of two boosts is not the exponential of the sum of their exponents, and the first correction is a compact rotation. With $\tilde{H}_{\Psi,k}=\frac{\theta_{\mathrm{rap},k}}{2}i\vec u_{\imath}$,

$$
\operatorname{Log}\bigl(\exp\tilde{H}_{\Psi,2}\exp\tilde{H}_{\Psi,1}\bigr)
=\tilde{H}_{\Psi,2}+\tilde{H}_{\Psi,1}+\frac12[\tilde{H}_{\Psi,2},\tilde{H}_{\Psi,1}]+\cdots,
\qquad
\frac12[\tilde{H}_{\Psi,2},\tilde{H}_{\Psi,1}]
=\frac{\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}}{4}\,\vec u_1\times\vec u_2 .
$$

The commutator is a real pure quaternion, hence a rotation generator, and its magnitude is the half-angle of the leading Wigner rotation. The leading angle is therefore

$$
\theta_{\mathrm{wgn}}\simeq\frac{\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}}{2}\sin\xi_{\mathrm{pot}},
$$

where $\xi_{\mathrm{pot}}$ is the angle between the two boost directions. For small rapidities this is the $\theta_{\mathrm{wgn}}\approx\frac12\theta_{\mathrm{rap}}\xi\sin\xi_{\mathrm{pot}}$ recorded in the summary, and for right angles and $\theta_{\mathrm{rap},1}=1,\theta_{\mathrm{rap},2}=0.5$ it gives $14.32^\circ$ against the exact $12.9146^\circ$. The ratio is $0.90$ at these rapidities and $0.99996$ at $(0.02,0.01)$: the defect is the first term of a series, not the exact angle.

**The exact factor.** The Cartan decomposition of the product is the exact statement,

$$
\boxed{\ \tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}=\tilde U_{\Psi,\mathrm b}\tilde U_{\mathrm{Wig}}\ }
\qquad
\tilde U_{\Psi,\mathrm b}=\sqrt{\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}\bigl(\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}\bigr)^{*}},
\qquad
\tilde U_{\mathrm{Wig}}\in SU(2).
$$

The positive factor is the net boost and the $*$-unitary factor is the Wigner rotation. This is the Cartan pairing of the composed boost: the amplitude is the boost, the phase is the rotation, and the split is exact. The BCH defect is its infinitesimal form; the two agree to first order in the rapidities and not beyond.

**The reading.** The Wigner rotation is the compact part of the BCH defect of two boost exponents. The Hamilton angle of a product is not the sum of the Hamilton angles, and the correction is a rotation: the boosts do not form a subgroup of the Lorentz group, and the composition law is twisted by the little group. The defect is the algebraic origin of the cocycle of the next section, and the reason a boost is a controlled rotation rather than a spin-independent operation.

**The boundary.** The defect is kinematic and exact; it is not a dynamical phase. The angle follows from the two rapidities and the angle between the axes, with no trajectory. Thomas precession is its time integral along an accelerated path, and that needs the orbit.

### The cocycle condition

The Wigner rotation of a composition is not additive, but it obeys a composition law inherited from the group. Writing $\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b},\tilde{V}_{\Phi})$ for the rotation and using $\tilde{V}_{\Phi,3} = \tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}\tilde{V}_{\Phi}\tilde U_{\Psi,\mathrm b,1}^{*}\tilde U_{\Psi,\mathrm b,2}^{*}$, a direct calculation gives
$$
\boxed{\ \tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi})
= \tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2},\tilde U_{\Psi,\mathrm b,1}\tilde{V}_{\Phi})\;\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi}) .\ }
$$
This is a **one-cocycle condition**: the rotation of the composed transformation is the rotation of the second evaluated at the momentum carried by the first, composed with the rotation of the first. The derivation is immediate from the definition. Writing $\tilde{V}_{\Phi,2} = \tilde U_{\Psi,\mathrm b,1}\tilde{V}_{\Phi}\tilde U_{\Psi,\mathrm b,1}^{*}$ and $\tilde{V}_{\Phi,3} = \tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}\tilde{V}_{\Phi}\tilde U_{\Psi,\mathrm b,1}^{*}\tilde U_{\Psi,\mathrm b,2}^{*}$, one has
$$
\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2},\tilde{V}_{\Phi,2})\,\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi})
= \tilde U_{\tilde{V}_{\Phi,3}}\tilde U_{\Psi,\mathrm b,2}\tilde U_{\tilde{V}_{\Phi,2}}^{-1}\;\tilde U_{\tilde{V}_{\Phi,2}}\tilde U_{\Psi,\mathrm b,1}\tilde U_{\tilde{V}_{\Phi}}^{-1}
= \tilde U_{\tilde{V}_{\Phi,3}}\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}\tilde U_{\tilde{V}_{\Phi}}^{-1}
= \tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi}),
$$
the trial element $\tilde U_{\tilde{V}_{\Phi,2}}$ cancelling between the two factors. Its content is that the Wigner rotation is not a representation — it is not a homomorphism from the group to $SU(2)$, because of the intermediate momentum argument — but a **cocycle twisted by the action on momentum**. This is the precise algebraic sense in which the little-group structure of a relativistic particle is a bundle rather than a direct product: the spin is attached to the momentum, and moving the base point changes the identification of the fibers.

The cocycle is the source of the momentum dependence, and therefore of every frame-dependent effect of the previous article: if the rotation were a homomorphism, it would be momentum-independent and no boost could correlate spin with momentum.

## The Boost as a Controlled Rotation

### The action on a superposition

On a state with definite momentum, the boost acts on the spin by the single $*$-unitary $\tilde U_{\mathrm{Wig}}$. On a superposition of momentum eigenstates it acts by a rotation on each branch,
$$
\boxed{\ v_{\tilde{Ξ}} = \sum_{\imath}\sqrt{w_i}\,v_{p_i}\otimes v_{\xi_i}
\ \longmapsto\
\sum_{\imath}\sqrt{w_i}\,v_{p_{i,2}}\otimes\bigl(\tilde U_{\mathrm{Wig},i}v_{\xi_i}\bigr)\ },
\qquad \tilde U_{\mathrm{Wig},i} = \tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b},\tilde{V}_{\Phi,i}),
$$
which is a **controlled $*$-unitary** in the standard sense of quantum information: the momentum plays the role of the control and the spin of the target, and the operation on the target is the branch-dependent Wigner rotation. When the branch momenta are orthogonal, the spin channel obtained by tracing the momentum is
$$
\tilde{Ϛ}_{\Psi}\ \longmapsto\ \sum_i w_i\,\tilde U_{\mathrm{Wig},i}\,\tilde{Ϛ}_{\Psi}\,\tilde U_{\mathrm{Wig},i}^{*} ,
$$
a mixed-$*$-unitary channel whose Kraus operators are the branch rotations.

The controlled form is not an approximation or a convenience; it is forced. A boost is a $*$-unitary on the full Hilbert space of spin and momentum, and it moves the momentum. If it factored as a momentum operation times a spin operation,
$$
\tilde U_{\Psi,\mathrm b} = \tilde{V}_{\Phi,\mathrm{mom}}(\tilde U_{\Psi,\mathrm b})\otimes\tilde u_{\mathrm r}(\tilde U_{\Psi,\mathrm b}),
$$
then the spin operation would be momentum-independent, the cocycle would be a homomorphism, and the third Lie bracket $[\tfrac12 i\vec e_j,\tfrac12 i\vec e_{\imath}] = -\epsilon_{j\imath l}\tfrac12\vec e_l$ would be contradicted: the composition of two boosts would have to be a boost with no rotation. The Wigner rotation is exactly the obstruction to that factorisation, and the controlled form is its operational statement.

### The information imprinted on a single spin

The information content of a boost, in its narrowest sense, is the rotation it imprints on a spin, and the amount is governed by the Wigner angle. For a boost of rapidity $\theta_{\mathrm{rap}}$ and a particle of rapidity $\xi = \mathrm{atanh}(v)$ at angle $\theta$ to the boost axis, the angle vanishes at $\theta = 0,\pi$ and is largest for transverse momentum, and for $\theta = \pi/2$ it is given exactly by
$$
\boxed{\ \tan\theta_{\mathrm{wgn}} = \frac{\sinh\theta_{\mathrm{rap}}\,\sinh\xi}{\cosh\theta_{\mathrm{rap}} + \cosh\xi} .\ }
$$
For a particle of speed $0.5$ this gives the following values, with the dephasing factor $\cos\theta_{\mathrm{wgn}}$ and the entropy $h((1+\cos\theta_{\mathrm{wgn}})/2)$ that the boost imprints on a transverse spin:

| $\theta_{\mathrm{rap}}$ | $\theta_{\mathrm{wgn}}$ | $\cos\theta_{\mathrm{wgn}}$ | $h\!\left(\frac{1+\cos\theta_{\mathrm{wgn}}}{2}\right)$ |
|---:|---:|---:|---:|
| $0.25$ | $3.81681^\circ$ | $0.997782$ | $0.012486$ |
| $0.50$ | $7.50939^\circ$ | $0.991423$ | $0.039902$ |
| $1.00$ | $14.11732^\circ$ | $0.969798$ | $0.112969$ |
| $1.50$ | $19.31699^\circ$ | $0.943703$ | $0.185020$ |
| $2.00$ | $23.06780^\circ$ | $0.920042$ | $0.242196$ |
| $3.00$ | $27.26584^\circ$ | $0.888891$ | $0.309540$ |

The rotation angle grows with the rapidity and saturates at a finite value; the dephasing factor falls and the entropy rises. The asymptotics are worth recording: for large $\theta_{\mathrm{rap}}$ and fixed $\xi$, $\tan\theta_{\mathrm{wgn}}\to\sinh\xi$, so the angle saturates at $\arctan(\sinh\xi)$ — the same finite angle for every transverse spin of the particle, in agreement with the velocity-addition limit — and the dephasing factor saturates at $\cos(\arctan(\sinh\xi)) = 1/\cosh\xi = \sqrt{1-v^{2}}$. Only in the ultrarelativistic limit $\xi\to\infty$ does this reach zero and the entropy approach one bit; for $v = 0.5$ the saturating angle is $30^\circ$, the dephasing factor $0.8660$, and the entropy $0.3546$. For small rapidities the angle is $\theta_{\mathrm{wgn}}\approx\tfrac12\theta_{\mathrm{rap}}\xi\sin\theta$, so the information a slow boost imprints on a spin is second order in the velocities.

**The parameters of a boost and of its rotation.** A boost has three parameters — a direction and a rapidity — while, once the momentum is fixed, its Wigner rotation has its axis determined by the two directions: the axis is perpendicular to both, so the whole rotation is summarised by the single angle $\theta_{\mathrm{wgn}}(\theta_{\mathrm{rap}},\theta)$. The map from boosts to rotations is therefore not injective, and a spin measurement cannot recover the boost completely: a boost and its rotation share the transverse plane, the rapidity is encoded only through the angle, and many boosts share a Wigner angle. A spin collinear with the boost conveys no information about the boost at all, up to phase.

**How well can a boost be read from a spin?** The transverse spin states produced by two different boosts are the dephased states with Bloch vectors of length $\cos\theta_{\mathrm{wgn},1}$ and $\cos\theta_{\mathrm{wgn},2}$ along the Wigner axis, and for qubits the trace distance between two such states is one half the Euclidean distance of their Bloch vectors,
$$
D(\tilde{Ϛ}_{\Psi,1},\tilde{Ϛ}_{\Psi,2}) = \tfrac12|\vec s_{\Psi,1}-\vec s_{\Psi,2}| = \tfrac12|\cos\theta_{\mathrm{wgn},1} - \cos\theta_{\mathrm{wgn},2}| .
$$
For a particle of speed $0.5$ at transverse momentum, boosts of rapidity $1$ and $1.5$ give angles $14.11732^\circ$ and $19.31699^\circ$, hence $D = \tfrac12(0.969798-0.943703) = 0.013048$: a single spin measurement distinguishes them with a bias of about one and a third per cent. Even the widely separated rapidities $0.5$ and $2$ give $D = \tfrac12(0.991423-0.920042) = 0.035691$, a bias of under four per cent. The rapidity is thus carried by the spin only weakly at moderate speed, and a boost is much more efficiently read out from the momentum of a particle than from its spin; the information content of the boost is concentrated in the transverse spin component, where the Wigner rotation acts.

## The Information Content of a Boost

### What the word means here

Four distinct notions of information content can be attached to a boost, and the framework keeps them apart.

**The parameter information.** The boost is labelled by a rapidity and a direction, a point of three-dimensional hyperbolic space. The parameter information is the classical information in that label: distinguishable boosts are distinguishable parameters, and the parameter manifold is a smooth three-dimensional space with a hyperbolic metric — the same space on which the velocity of a relativistic particle lives.

**The channel information.** The boost is a quantum channel on the spin once the momentum is traced, and its information content is the set of states it can produce from a given input. For a single-particle transverse spin this is the dephasing channel of the previous section, whose output is determined by $\cos\theta_{\mathrm{wgn}}$; two boosts with the same Wigner rotation act identically on every transverse spin and are indistinguishable by spin measurements alone.

**The correlation information.** The boost can transfer information from the momentum to the spin, creating spin–momentum correlation; the amount transferred is the entropy $h((1+r_{\mathrm{red}})/2)$ of the reduced spin state, which is the entropy of the correlation the boost has created. This is the only sense in which a boost creates information rather than moving it, and it is bounded by one bit per qubit per boost by the ordinary bounds on a two-level system.

**The holonomy information.** A boost is a point of a curved parameter space, and a path of boosts can carry information in its shape rather than its endpoints. This is the subject of the next section.

### The boost as an operation

Two operational statements summarise the interpretation. First, a boost is a $*$-unitary operation, so it cannot increase the total information of a closed system; what it does is redistribute the information between the spin and momentum factors, and the reduced spin state loses purity exactly to the extent that correlation is created. Second, a boost is a **free operation** in the relativistic description, in the sense that an observer may change frames at will and the laws are frame-independent; but the spin state is not frame-independent, so the freedom has a price, and the price is the Wigner rotation. The information content of a boost is the information an observer must know about the boost in order to undo its effect on a spin: the pair (angle, axis), which is the same data as the rotation itself.

## The Holonomy of a Boost Path

### A closed loop that returns the frame but not the spin

The curvature of the boost connection is exhibited by transporting a spin around a closed path in velocity space. Consider the path that takes the rest frame to the velocity $\vec v_1$ by a boost along $x$ of rapidity $a$, then to a velocity $\vec v_2$ by a boost along $y$ of rapidity $b$, then back to rest by the standard boost that carries $\vec v_2$ to zero,
$$
\tilde{P}_{\Phi} = \tilde U_{\vec v_2}\,\tilde U_{\Psi,\mathrm b,y}(b)\,\tilde U_{\Psi,\mathrm b,x}(a) .
$$
The four-velocity returns to its starting value by construction, so $\tilde{P}_{\Phi}$ fixes $i\,e_t$ and, being unit-norm, lies in $SU(2)$: the path leaves a pure rotation. For four loops,

| $a$ | $b$ | $\text{angle}$ | $\text{axis}$ |
|---:|---:|---:|---|
| $0.5$ | $0.5$ | $6.86557^\circ$ | $\vec u_z$ |
| $1.0$ | $0.5$ | $12.91464^\circ$ | $\vec u_z$ |
| $1.0$ | $1.0$ | $24.10915^\circ$ | $\vec u_z$ |
| $1.5$ | $1.0$ | $32.71532^\circ$ | $\vec u_z$ |

with rotors $\tilde{P}_{\Phi} = 0.99821\,e_t + 0.05988\,\vec e_z$, $0.99366\,e_t + 0.11246\,\vec e_z$, $0.97795\,e_t + 0.20884\,\vec e_z$, and $0.95952\,e_t + 0.28163\,\vec e_z$. Each is $*$-unitary, fixes the rest four-velocity, and is a rotation about the normal to the plane of the loop. The entry $(a,b)=(1,0.5)$ is the same rotation as the two-boost composition of the worked example, as it must be: the two constructions differ only in the way the second boost is closed.

**The angle is the area.** For small rapidities the holonomy angle is bilinear in the two loop parameters,
$$
\boxed{\ \theta_{\mathrm{wgn}} \simeq \tfrac12\,a\,b\ },
$$
and $\tfrac12 ab$ is exactly the area enclosed by the loop in velocity space: the vertices of the path are at rapidities $(0,0)$, $(a,0)$, and $(a,b)$ in the $(v_x,v_y)$ plane, and the enclosed area is $\tfrac12 ab$. The coefficient has been confirmed numerically, giving $\theta_{\mathrm{wgn}}/(ab) = 0.499792$ at $a = b = 0.05$ and drifting slowly below $1/2$ as the rapidities grow, through $0.497921$ at $(0.2,0.1)$ to $0.492514$ at $(0.3,0.3)$. The holonomy is therefore the **curvature integral**: the rotation angle accumulated around a loop is the area the loop encloses, the discrete statement of Gauss–Bonnet for the boost connection, and the reason the Thomas precession rate is proportional to the area swept by the velocity per unit time.

This is the **holonomy** of the boost connection. Its defining property is that it is *path-dependent*: the endpoints of the path are the same point — rest — and yet the transformation is not the identity. A closed path in velocity space with a different shape gives a different rotation, with the same endpoints, so the rotation is a function of the path and not of the point. That is the defining property of a curvature, and it is why the boost parameter space cannot be treated as a flat arena in which frames are simply relabelled.

### Thomas precession as the time integral of the holonomy

For a particle that is accelerated along a curved worldline, the velocity traces a path in velocity space, and the holonomy accumulated over the path is a continuous rotation of the spin. The rate form of the same statement is **Thomas precession**, and it is the standard physical face of the holonomy:
$$
\frac{d\vec\Omega_{\mathrm{T}}}{dr'_t} = -\frac{\gamma-1}{v^2}\,\vec v\times\frac{d\vec v}{dr'_t},
\qquad
\vec\omega_{\mathrm{T}}=\frac{d\vec\Omega_{\mathrm{T}}}{dr'_t},
$$
an angle swept per unit material length, a twist proportional to the acceleration and to $\gamma-1$, with the angular velocity of the precession equal to that twist because the clock is the length $r'_t=t'$. The biquaternion expression of the same rate is the commutator of the infinitesimal boosts of the path, and the accumulated rotation is the product of the trip. The companion exercise treats the precession directly; here it is recorded as the infinitesimal form of the closed-loop statement above.

The information interpretation of the holonomy is the sharpest statement available. Two observers who follow different paths between the same two frames — the same initial and final four-velocity — and who each keep a gyroscope, will disagree about the orientation of a spin by the accumulated rotation. The disagreement is not an error and not a measurement artefact; it is the curvature of the boost parameter space, and it means that the frame label does not determine the spin frame. The extra data needed to reconstruct the spin state is a path, i.e. the holonomy, and that is the information content of a sequence of boosts beyond the information in its endpoints.

## The Boost in the Two Sectors

The structural companion's split reads the Wigner rotation sharply. The boost generators are the pure elements $i\vec e_{\imath}$ of the scalar-free **informational** sector, while the rotation they generate lies in the scalar-free **material** sector,
$$
\tilde U_{\mathrm{Wig}} = \cos\frac{\theta_{\mathrm{wgn}}}{2}e_t + \sin\frac{\theta_{\mathrm{wgn}}}{2}\vec u_{\mathrm r}, \qquad \vec u_{\mathrm r}\cdot\mathbf{e}\in\mathbb{B}_{\Phi,0} .
$$
A boost is therefore an informational generator whose observable residue is a material rotation, and the map between them is the bracket $[\tfrac12 i\vec e_j,\tfrac12 i\vec e_{\imath}] = -\epsilon_{j\imath l}\tfrac12\vec e_l$ that carries the informational sector into the material one. The information content of a boost, read this way, is the material image of an informational operation: the rapidity, which is the parameter of an element of the informational sector, appears to an observer as an angle in the material sector, and it does so through a map that is a cocycle rather than a homomorphism. The same structure appeared in the relativistic-qubit article as the null-vector map, which carries an informational state to a material light direction; here it appears at the level of the generators, and the compact, material character of the image is what makes it observable as a rotation rather than as a boost.

Three algebraic facts about a boost are therefore three faces of one statement. The Cartan decomposition says that every frame transformation is a boost times a rotation, $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$. The cocycle condition says that the spin part of that product is twisted by the momentum. The holonomy says that the twist has curvature. Together they say that the boost parameter space is not a flat arena of frame labels but a curved space of operations, and that the information a boost carries about itself is the rotation it leaves behind.

## Summary

A boost is the Hermitian unit-norm biquaternion $\tilde U_{\Psi,\mathrm b} = \cosh(\theta_{\mathrm{rap}}/2)e_t + i\sinh(\theta_{\mathrm{rap}}/2)\vec u_{\mathrm b}$. It acts on four-vectors by congruence, preserving the biquaternion norm, and on spinors by a non-$*$-unitary left multiplication. Its product with another boost is not a boost: the Cartan decomposition writes
$$
\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1} = \tilde U_{\Psi,\mathrm b}\,\tilde U_{\mathrm{Wig}}, \qquad \tilde U_{\mathrm{Wig}}\in SU(2),
$$
and the compact factor is the **Wigner rotation**
$$
\boxed{\ \tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b},\tilde{V}_{\Phi}) = \tilde U_{\tilde{V}_{\Phi,2}}\tilde U_{\Psi,\mathrm b}\tilde U_{\tilde{V}_{\Phi}}^{-1}\ },
\qquad \tilde{V}_{\Phi,2} = \tilde U_{\Psi,\mathrm b}\tilde{V}_{\Phi}\tilde U_{\Psi,\mathrm b}^{*} ,
$$
obeying the cocycle condition $\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi}) = \tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2},\tilde U_{\Psi,\mathrm b,1}\tilde{V}_{\Phi})\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi})$. For a boost along $x$ of rapidity $1$ followed by one along $y$ of rapidity $0.5$, the rotation is $0.99366\,e_t+0.11246\,\vec e_z$, an angle of $12.9146^\circ$ about $\vec u_z$.

Operationally the boost is a **controlled rotation**: on a momentum superposition it acts as $\sum_{\imath}v_{p_{i,2}}v_{p_i}^{\dagger}\otimes\tilde U_{\mathrm{Wig},i}$, with the momentum as control and the branch-dependent Wigner rotation as the operation on the target. The factorisation into a momentum operation times a spin operation is forbidden by the bracket $[\tfrac12 i\vec e_j,\tfrac12 i\vec e_{\imath}] = -\epsilon_{j\imath l}\tfrac12\vec e_l$, and the Wigner rotation is the obstruction. The angle is zero for collinear boosts and exact for transverse ones, $\tan\theta_{\mathrm{wgn}} = \sinh\theta_{\mathrm{rap}}\sinh\xi/(\cosh\theta_{\mathrm{rap}}+\cosh\xi)$; it grows with the rapidity towards $\arctan(\sinh\xi)$, so the entropy imprinted on a transverse spin, $h((1+\cos\theta_{\mathrm{wgn}})/2)$, approaches $h((1+1/\cosh\xi)/2)$ and reaches one bit only in the ultrarelativistic limit, while for small rapidities $\theta_{\mathrm{wgn}}\approx\tfrac12\theta_{\mathrm{rap}}\xi\sin\theta$. The information a boost carries is the pair (angle, axis) of its Wigner rotation, and a spin collinear with the boost carries none of it.

Because the boost parameter space is curved, a closed path of boosts that returns the four-velocity to its starting value returns the spin only up to a rotation. For the loop $0\to\vec v_1\to\vec v_2\to0$ with a boost along $x$ of rapidity $a$ and one along $y$ of rapidity $b$, the holonomy is a rotation about $\vec u_z$ by $6.86557^\circ$, $12.91464^\circ$, $24.10915^\circ$, and $32.71532^\circ$ for $(a,b) = (0.5,0.5)$, $(1,0.5)$, $(1,1)$, $(1.5,1)$. This is the Thomas–Wigner holonomy, and its rate form is Thomas precession; it is the information a path of boosts carries beyond the information in its endpoints.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2}e_t + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | Boost rotor, $\langle\tilde U_{\Psi,\mathrm b}\rangle_{\natural} = 1$, Hermitian |
| $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | General Lorentz rotor; its boost factor is $\tilde U_{\Psi,\mathrm b}$ and its rotation factor is the Wigner rotation $\tilde u_{\mathrm r}=\tilde U_{\mathrm{Wig}}$ |
| $\theta_{\mathrm{rap}}$ | Rapidity |
| $\vec u_{\mathrm b}$ | Boost direction |
| $\xi = \mathrm{atanh}(v)$ | Particle rapidity |
| $\tfrac12 i\vec e_{\imath}\in\mathbb{B}_{\Psi,0}$ | Boost generators (pure elements, informational) |
| $\tfrac12\vec e_{\imath}\in\mathbb{B}_{\Phi,0}$ | Rotation generators (pure elements, material, compact) |
| $[\tfrac12 i\vec e_j,\tfrac12 i\vec e_{\imath}] = -\epsilon_{j\imath l}\tfrac12\vec e_l$ | Non-closure of the boosts |
| $SL(2,\mathbb{C}) = SU(2)\cdot\exp(p)$ | Cartan decomposition |
| $\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b},\tilde{V}_{\Phi})$ | Wigner rotation, $\in SU(2)$ |
| $\theta_{\mathrm{wgn}}$, $\vec u_{\mathrm r}$ | Wigner angle and axis, $\vec u_{\mathrm r}\perp\vec u_{\mathrm b},\vec u_p$ |
| $\varrho\,e^{i\theta_{\mathrm{pha}}}=e_t$, $\vec U=i\vec u_{\mathrm b}$, $\Theta=\theta_{\mathrm{rap}}/2$ | Hamilton data of a boost on the Hermitian axis |
| $\frac12[\tilde{H}_{\Psi,2},\tilde{H}_{\Psi,1}]=\frac{\theta_{\mathrm{rap},1}\theta_{\mathrm{rap},2}}{4}\vec u_1\times\vec u_2$ | First BCH defect of two boosts; the leading Wigner rotation generator |
| $\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi}) = \tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,2},\tilde U_{\Psi,\mathrm b,1}\tilde{V}_{\Phi})\tilde U_{\mathrm{Wig}}(\tilde U_{\Psi,\mathrm b,1},\tilde{V}_{\Phi})$ | Cocycle condition |
| $\sum_{\imath}v_{p_{i,2}}v_{p_i}^{\dagger}\otimes\tilde U_{\mathrm{Wig},i}$ | Boost as a controlled rotation |
| $\tan\theta_{\mathrm{wgn}} = \sinh\theta_{\mathrm{rap}}\sinh\xi/(\cosh\theta_{\mathrm{rap}}+\cosh\xi)$ | Exact angle at $\theta = \pi/2$ |
| $h\!\left(\frac{1+\cos\theta_{\mathrm{wgn}}}{2}\right)$ | Spin entropy imprinted on a transverse spin |
| $\tilde{P}_{\Phi} = \tilde U_{\vec v_2}\tilde U_{\Psi,\mathrm b,y}(b)\tilde U_{\Psi,\mathrm b,x}(a)$ | Holonomy of a closed velocity loop |
| $d\vec\Omega_{\mathrm{T}}/dr'_t = -\frac{\gamma-1}{v^2}\vec v\times d\vec v/dr'_t$, $\vec\omega_{\mathrm{T}}=d\vec\Omega_{\mathrm{T}}/dr'_t$ | Thomas precession, as a twist and as a rate |

## Further Reading

- E. P. Wigner, "On unitary representations of the inhomogeneous Lorentz group," *Annals of Mathematics* **40** (1939) 149–204, for the little group and the original Wigner rotation.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the Hamilton angle, the two regimes, the Cartan amplitude and the BCH defect.
- *The Root Pairing of the Polar Decomposition of Biquaternions*, for the Hamilton angle with a complex axis.
- L. H. Thomas, "The motion of the spinning electron," *Nature* **117** (1926) 514, for the precession of the spin of an accelerated electron.
- L. H. Thomas, "The kinematics of an electron with an axis," *Philosophical Magazine* **3** (1927) 1–22, for the detailed kinematical derivation.
- F. R. Halpern, *Special Relativity and Quantum Mechanics* (Prentice-Hall, 1968), for the Wigner rotation and its composition properties.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 3rd ed., 1998), for Thomas precession and the composition of non-collinear boosts.
- M. V. Berry and M. Visser, "Lorentz boosts and Wigner rotations: self-adjoint complexified quaternions," *Physics* **3** (2021) 352–366, for the same boost rotor written as the quaternion square root of the relative four-velocity, the explicit formulas for the composition of four-velocities and for the Wigner angle, and the reading of the Wigner rotation as the failure of associativity of that composition. Their complexified quaternions are the corpus's biquaternions, and their self-adjoint element is the corpus's Hermitian boost rotor.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the little-group construction and the transformation of one-particle states.
- Asher Peres and Daniel R. Terno, "Quantum information and relativity theory," *Reviews of Modern Physics* **76** (2004) 93–123, for the Wigner rotation as an operation in relativistic quantum information.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor description of boosts and the composition of rotations.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for controlled $*$-unitary operations and the channel formalism.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the spinor description of the Lorentz group and its subgroups.
