# __Spin Entropy and the Lorentz Group in Biquaternionic Form__

----> <a href="../articles_physics_simplified/spin-entropy-and-the-lorentz-group-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The entropy of a spin state measures the observer's ignorance about the spin, and in a relativistic theory the natural question is how that ignorance changes from frame to frame. The framework answers it with a single algebraic object. A state of the qubit is a positive unit-weight element of the Hermitian sector,
$$
\tilde{Ϛ}_{\Psi} = \tfrac12\bigl(e_t + i\vec s_{\Psi}\bigr), \qquad |\vec s_{\Psi}|\leq 1 ,
$$
and its von Neumann entropy is the binary entropy of the Bloch radius,
$$
S(\tilde{Ϛ}_{\Psi}) = h\!\left(\frac{1+|\vec s_{\Psi}|}{2}\right),
\qquad h(p) = -p\log_2 p - (1-p)\log_2(1-p).
$$
The radius is fixed by the algebra's biquaternion norm, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac14(1-|\vec s_{\Psi}|^2)$, so, writing $N:=\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$, the spin entropy is a function of $N$ alone and is therefore an **algebraic invariant**: it is the same function of the biquaternion norm for every state, and it can be written
$$
S(\tilde{Ϛ}_{\Psi}) = h\!\left(\frac{1+\sqrt{1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}}{2}\right).
$$
This is the article's central structural statement, and the Lorentz group is read through it.

Three further results follow, and they are the content of the article. First, the entropy is invariant under the compact subgroup: $SU(2)$ conjugation preserves the biquaternion norm and hence the entropy, and the entropy is in fact a complete invariant of the little-group orbit of a state, so it is the coordinate on the orbit space of the compact group. Second, the entropy is invariant under the **physical** action of a Lorentz transformation at sharp momentum, because that action is the $*$-unitary Wigner rotation; the entropy is not invariant under the non-$*$-unitary congruence of the algebra, but the congruence is not a state transformation, and its effect is to move a state off the unit-weight slice while preserving the unnormalized biquaternion norm. Third, when the momentum is uncertain, the boost acts by a mixed-$*$-unitary channel whose effect on the entropy is an increase bounded by one bit per qubit, and the increase is governed by the Wigner angle, saturating at $h((1+\sqrt{1-v^2/c^2})/2)$ for a particle of speed $v$ transverse to the boost.

The findings are stated in advance.

1. **The entropy is a function of the biquaternion norm alone.** For a state, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac14(1-|\vec s_{\Psi}|^2)$ and $S = h((1+\sqrt{1-4N})/2)$; it vanishes on the pure states ($N = 0$) and equals one bit on the maximally mixed state ($N = \tfrac14$).
2. **The compact subgroup leaves it invariant.** Conjugation by any $*$-unitary element preserves $\langle\cdot\rangle_{\natural}$ and hence $S$; since $SU(2)$ acts transitively on the spheres of the Bloch ball, the entropy is constant on every $SU(2)$ orbit and is a complete invariant of that orbit.
3. **The physical Lorentz action leaves it invariant at sharp momentum.** The Wigner rotation is $*$-unitary, so $\langle\tilde U_{\mathrm{Wig}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig}}^{*}\rangle_{\natural} = \langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$ and the spin entropy is frame-independent for a momentum eigenstate.
4. **The non-$*$-unitary congruence is not the state action.** The congruence preserves the unnormalized biquaternion norm but not the trace, so after normalization the radius is scaled; the maximally mixed state is carried to $\vec s_{\Psi} = \tanh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b}$, a *purer* state, with the entropy $h((1+\tanh\theta_{\mathrm{rpd}})/2)$ falling towards zero. A channel is linear and trace-preserving and cannot rescale the trace of a state; a unital channel cannot raise the purity of a state. The congruence does both, which is the cleanest demonstration that it is a map on the algebra and not on the state space.
5. **Momentum uncertainty makes the entropy frame-dependent.** The boost's channel is unital, so the maximally mixed state is fixed, but a non-maximally-mixed state is dephased by the Wigner angle and its entropy rises; for a transverse spin the entropy is $h((1+\cos\alpha)/2)$ with $\alpha$ the Wigner angle.
6. **The entropy labels the little-group orbit.** The quotient of the Bloch ball by $SU(2)$ is the interval of radii, and the entropy is a bijection from that interval onto $[0,1]$ bit; the Lorentz group acts on the orbit label only through the momentum, so the entropy of a sharp-momentum state is a genuine little-group invariant.

The notation is that of the foundational articles: $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, quaternion units $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$, central scalar $i$, reduction $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$, biquaternion norm $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$, Hermitian sector $\mathbb{B}_{\Psi}$, anti-Hermitian sector $\mathbb{B}_{\Phi}$, and the matrix model $\mathsf{M}_2$. The state is $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$; the spin operators are $\tilde{S}_{\Psi,k} =\frac{h}{4\pi}i\vec e_{\imath}$; the Wigner rotation is $\tilde U_{\mathrm{Wig}}(\tilde U_{\mathrm{lor}},\tilde V_{\Phi}) = \tilde U_{\mathrm{lor},\tilde V_{\Phi,2}}\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor},\tilde V_{\Phi}}{}^{-1}\in SU(2)$, with $\tilde U_{\mathrm{lor}}$ the Lorentz rotor, the unit-norm biquaternion whose congruence is the Lorentz transformation, $\tilde U_{\mathrm{lor},\tilde V_{\Phi}}$ the standard boost carrying $\tilde V_{\Phi}$ to rest, and $\tilde V_{\Phi,2}=\tilde U_{\mathrm{lor}}\tilde V_{\Phi}\tilde U_{\mathrm{lor}}{}^{*}$.

The companion articles supply the pieces:
- Companion article *The Relativistic Qubit in Biquaternionic Form*, for the state space, the Bloch ball, and the little group.
- Companion article *Frame-Dependent Entanglement and Relativistic Quantum Information in Biquaternionic Form*, for the channel induced by a boost on a momentum superposition.
- Companion article *The Wigner Rotation and the Information Content of a Boost in Biquaternionic Form*, for the Wigner angle, its momentum dependence, and its holonomy.
- Companion article *The Bloch Ball as the Normalised Slice of the Future Light Cone*, for the geometry of the state space.
- Companion article *Quantum Physics in Biquaternionic Form*, for the idempotents, the Born pairing, and the conjugation action.
- Companion article *States, Observables and the Born Weight*, for the plain form and its scalar reading, and the Hermitian sector.
- Companion article *The Lorentz Group in Biquaternionic Form: Structure and Representations*, for the little group and the Casimir invariants.

## The Spin Entropy of a State

### Definition and the biquaternion-norm expression

A state of the qubit is a positive element of $\mathbb{B}_{\Psi}$ of unit trace,
$$
\tilde{Ϛ}_{\Psi} = \tfrac12\bigl(e_t + i\vec s_{\Psi}\bigr), \qquad \vec s_{\Psi}\in\mathbb{R}^3, \qquad |\vec s_{\Psi}|\leq 1 ,
$$
its eigenvalues are $\tfrac12(1\pm|\vec s_{\Psi}|)$, and its von Neumann entropy is
$$
S(\tilde{Ϛ}_{\Psi}) = -\sum_i\eta_i\log_2\eta_i = h\!\left(\frac{1+|\vec s_{\Psi}|}{2}\right).
$$
The entropy is zero on the pure states $|\vec s_{\Psi}| = 1$, maximal and equal to $\log_2 2 = 1$ bit on the maximally mixed state $\vec s_{\Psi} = 0$, and monotonically decreasing in $|\vec s_{\Psi}|$. A short table of the function is

| $|\vec s_{\Psi}|$ | $0$ | $0.25$ | $0.5$ | $0.75$ | $1$ |
|---|---|---|---|---|---|
| $S$ | $1.000000$ | $0.954434$ | $0.811278$ | $0.543564$ | $0$ |

in bits.

The biquaternion norm evaluates on a state to
$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tilde{Ϛ}_{\Psi}\tilde{Ϛ}_{\Psi}^{\natural} = \tfrac14\bigl(1-|\vec s_{\Psi}|^2\bigr)e_t ,
$$
because the scalar part contributes $\tfrac14$ and the vector term contributes $-\tfrac14(i\vec s_{\Psi})^2 = -\tfrac14|\vec s_{\Psi}|^2$. Hence $|\vec s_{\Psi}| = \sqrt{1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}$ and
$$
\boxed{\,S(\tilde{Ϛ}_{\Psi}) = h\!\left(\frac{1+\sqrt{1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}}{2}\right)}
$$
The entropy is a function of the single algebraic invariant $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$, which ranges over $[0,\tfrac14]$ for states. This is the sense in which the spin entropy is intrinsic to the algebra rather than to a chosen representation: it is computed from the biquaternion norm and the binary entropy, with no reference to a basis, a Hamiltonian, or a frame.

### The Born weights and the entropy

The entropy can equally be read off from the Born pairing, which is the framework's primitive. For the two idempotents along the Bloch direction,
$$
\tilde\Pi_{\mathrm{id},1,2} = \tfrac12\bigl(e_t \pm i\vec s_{\Psi}/|\vec s_{\Psi}|\bigr),
\qquad
\tilde\Pi_{\mathrm{id},1,2}^2 = \tilde\Pi_{\mathrm{id},1,2},\quad \tilde\Pi_{\mathrm{id},1}\tilde\Pi_{\mathrm{id},2} = 0,\quad \tilde\Pi_{\mathrm{id},1} + \tilde\Pi_{\mathrm{id},2} = e_t ,
$$
the Born weights of the state are the normalised Hermitian form, read through the traces
$$
w_\pm = \frac{\langle\tilde{Ϛ}_{\Psi},\tilde\Pi_{\mathrm{id},1,2}\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}} = \frac{\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},1,2}^{*})}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})} = \frac{\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},1,2})}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})} = \frac{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},1,2}^{*})}{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})} = \frac{1\pm|\vec s_{\Psi}|}{2},
\qquad w_+ + w_- = 1 ,
$$
the star in the last trace being inert and the unstarred trace real and non-negative, and the von Neumann entropy is the Shannon entropy of these two weights,
$$
S(\tilde{Ϛ}_{\Psi}) = -w_+\log_2 w_+ - w_-\log_2 w_- .
$$
The entropy is therefore the information content of the framework's own probability rule, evaluated on the two complementary outcomes that a spin measurement along the Bloch direction can produce; the biquaternion norm and the Born pairing give the same number, as they must, because both are built from the trace and the involution.

### The entropy is a complete little-group invariant

Let $\tilde Q\in SU(2)$ be a $*$-unitary element and let $\tilde{Ϛ}_{\Psi}$ be a state. The biquaternion norm is multiplicative,
$$
\langle\tilde{Q}_1\tilde{Q}_2\rangle_{\natural} = \langle\tilde{Q}_1\rangle_{\natural}\langle\tilde{Q}_2\rangle_{\natural},
$$
and $\langle\tilde{U}\rangle_{\natural} = \langle\tilde{U}^{*}\rangle_{\natural} = 1$, so
$$
\langle\tilde{U}\tilde{Ϛ}_{\Psi}\tilde{U}^{*}\rangle_{\natural} = \langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} ,
\qquad\text{hence}\qquad
S(\tilde{U}\tilde{Ϛ}_{\Psi}\tilde{U}^{*}) = S(\tilde{Ϛ}_{\Psi}) .
$$
The action of $SU(2)$ on the Bloch ball is the rotation action, whose orbits are the spheres $|\vec s_{\Psi}| = \text{const}$; the quotient of the state space by the group is therefore the interval of radii $[0,1]$, and the entropy is a continuous bijection from that interval onto the interval $[0,1]$ bit,
$$
\text{state space}/SU(2) = [0,1]\ \xrightarrow[\ \sim\ ]{\ S\ }\ [0,1]\ \text{bit} .
$$
Two states of the qubit are related by a rotation if and only if they have the same entropy. The entropy is thus the **coordinate on the orbit space of the little group**, and this is the group-theoretic content of the statement that "the spin is the only internal degree of freedom of a massive particle": the internal state is exhausted, up to a rotation, by its entropy.

## The Lorentz Action on the Spin Entropy

### The physical action at sharp momentum

The physical action of a Lorentz transformation on a spin state at definite four-velocity is the Wigner rotation,
$$
\tilde{Ϛ}_{\Psi} \ \longmapsto\ \tilde U_{\mathrm{Wig}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig}}^{*}, \qquad \tilde U_{\mathrm{Wig}} = \tilde U_{\mathrm{Wig}}(\tilde U_{\mathrm{lor}},\tilde V_{\Phi})\in SU(2) .
$$
Since $\tilde U_{\mathrm{Wig}}$ is $*$-unitary, the previous computation applies verbatim,
$$
\boxed{\ \langle\tilde U_{\mathrm{Wig}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig}}^{*}\rangle_{\natural} = \langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}, \qquad
S(\tilde U_{\mathrm{Wig}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig}}^{*}) = S(\tilde{Ϛ}_{\Psi})\ } ,
$$
and the spin entropy of a momentum eigenstate is a **Lorentz invariant**. This is the entropy form of the sharp-momentum theorem of the relativistic-qubit article, and it is exact: a frame change rotates the spin and leaves its entropy alone, because a rotation moves a state along its $SU(2)$ orbit and the entropy is constant on the orbit.

### The non-$*$-unitary congruence is not a state transformation

The congruence of the algebra,
$$
\tilde{Ϛ}_{\Psi}\ \longmapsto\ \tilde U_{\mathrm{lor}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*} ,
$$
preserves the **unnormalized** biquaternion norm, again by multiplicativity and $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural} = 1$,
$$
\langle\tilde U_{\mathrm{lor}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural} = \langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} ,
$$
but it does not preserve the trace: $2\,\mathrm{Sc}(\tilde U_{\mathrm{lor}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*}) = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*}\tilde U_{\mathrm{lor}}) = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*}\tilde U_{\mathrm{lor}}) \neq 1$. The physical state is the normalized element, and its biquaternion norm acquires a factor,
$$
N\!\left(\frac{\tilde U_{\mathrm{lor}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*}}{2\,\mathrm{Sc}(\tilde U_{\mathrm{lor}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*})}\right)
= \frac{\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}{2\,\mathrm{Sc}(\tilde U_{\mathrm{lor}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*})^2} .
$$
For the maximally mixed state twice the scalar part is $\cosh\theta_{\mathrm{rpd}}$, and the normalized element has
$$
N = \frac{1/4}{\cosh^2\theta_{\mathrm{rpd}}}, \qquad
|\vec s_{\Psi}| = \sqrt{1-4N} = \tanh\theta_{\mathrm{rpd}} ,
$$
so the congruence carries the maximally mixed state to the Bloch vector
$$
\vec s_{\Psi} = \tanh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b} ,
$$
a state *closer to the pure boundary*, with entropy $h((1+\tanh\theta_{\mathrm{rpd}})/2)$ decreasing as the rapidity grows:

| $\theta_{\mathrm{rpd}}$ | $0.2$ | $0.5$ | $1.0$ | $1.5$ | $2.5$ |
|---|---|---|---|---|---|
| $h\!\left(\frac{1+\tanh\theta_{\mathrm{rpd}}}{2}\right)$ | $0.971713$ | $0.839942$ | $0.527065$ | $0.275360$ | $0.057967$ |

A genuine quantum channel is linear and trace-preserving and cannot rescale the trace of a state; a unital channel cannot raise its purity. The congruence does both, and the demonstration is decisive. The congruence is a map on the algebra — it is the correct action on the spinor ray and on the unnormalized idempotent — but it is not the transformation of the physical spin state, and the entropy is the quantity that exposes the difference most sharply.

### The channel at uncertain momentum

When the momentum is uncertain, the boost acts branch by branch on the spin and the physical spin state is the output of the mixed-$*$-unitary channel
$$
\tilde{Ϛ}_{\Psi}\ \longmapsto\ \sum_i w_i\,\tilde U_{\mathrm{Wig},i}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig},i}^{*}, \qquad \tilde U_{\mathrm{Wig},i} = \tilde U_{\mathrm{Wig}}(\tilde U_{\mathrm{lor}},\tilde V_{\Phi,i}) .
$$
The channel is unital — the identity is fixed, because every $\tilde U_{\mathrm{Wig},i}$ is $*$-unitary — so the maximally mixed state is invariant; in the symmetric two-branch configuration below, the entropy of a state is unchanged only if the state is a fixed point of every branch rotation. In the symmetric two-branch configuration the channel is the dephasing about the Wigner axis, the transverse Bloch components are damped by $\cos\alpha$, and the entropy becomes $h((1+\cos\alpha)/2)$ for a purely transverse initial state. For a particle of speed $0.5c$ at transverse momentum,

| $\theta_{\mathrm{rpd}}$ | $0.5$ | $1.0$ | $2.0$ | $3.0$ | $5.0$ |
|---|---|---|---|---|---|
| $\alpha$ | $7.50939^\circ$ | $14.11732^\circ$ | $23.06780^\circ$ | $27.26584^\circ$ | $29.61619^\circ$ |
| $h\!\left(\frac{1+\cos\alpha}{2}\right)$ | $0.039902$ | $0.112969$ | $0.242196$ | $0.309540$ | $0.348220$ |

The entropy rises with the rapidity and saturates, in the large-rapidity limit, at
$$
h\!\left(\frac{1+\sqrt{1-v^2/c^2}}{2}\right) ,
$$
which for $v = 0.5c$ is $h((1+0.866025)/2) = h(0.933013) = 0.354578$. Only in the ultrarelativistic limit $v\to c$ does the saturating entropy reach one bit. The entropy can therefore increase under a boost only when the momentum is uncertain, and the amount is a function of the Wigner angle, which is a function of the rapidity and of the angle between the boost and the momentum.

### The general dephasing formula

For an arbitrary initial Bloch vector and a dephasing about the Wigner axis $\vec u_{\mathrm r}$ with damping factor $\cos\alpha$, the channel acts on the Bloch vector by
$$
\vec s_{\Psi}\ \longmapsto\ \vec s_{\Psi,2} = (\vec s_{\Psi}\cdot\vec u_{\mathrm r})\,\vec u_{\mathrm r}
+ \cos\alpha\bigl(\vec s_{\Psi} - (\vec s_{\Psi}\cdot\vec u_{\mathrm r})\vec u_{\mathrm r}\bigr),
$$
that is, it leaves the component along the axis untouched and shrinks the transverse component by $\cos\alpha$. Hence
$$
\boxed{\ |\vec s_{\Psi,2}|^2 = (\vec s_{\Psi}\cdot\vec u_{\mathrm r})^2 + \cos^2\alpha\bigl(|\vec s_{\Psi}|^2 - (\vec s_{\Psi}\cdot\vec u_{\mathrm r})^2\bigr),
\qquad
S_2 = h\!\left(\frac{1+|\vec s_{\Psi,2}|}{2}\right)\ } ,
$$
and the entropy is unchanged only for $\vec s_{\Psi}\parallel\vec u_{\mathrm r}$ or $\alpha = 0$. Some values for the Wigner angle of a rapidity-$1$ boost at transverse momentum, $\alpha = 14.11732^\circ$ and $\cos\alpha = 0.969798$, are

| $|\vec s_{\Psi}|$ | $\angle(\vec s_{\Psi},\vec u_{\mathrm r})$ | $|\vec s_{\Psi,2}|$ | $S_2$ |
|---:|---:|---:|---:|
| $1$ | $45^\circ$ | $0.985015$ | $0.063669$ |
| $1$ | $90^\circ$ | $0.969798$ | $0.112969$ |
| $0.5$ | $45^\circ$ | $0.492507$ | $0.817162$ |
| $0.5$ | $90^\circ$ | $0.484899$ | $0.823027$ |
| $0.25$ | $60^\circ$ | $0.244359$ | $0.956488$ |

In every case the entropy increases, the increase is larger for a purer state and for transverse orientation, and the maximally mixed state $|\vec s_{\Psi}| = 0$ is fixed for every $\alpha$. The formula also shows the sense in which the boost's effect on a spin is a *partial* dephasing: the component along the Wigner axis is the decoherence-free direction of the channel, and it is only this component that survives the momentum average without loss of purity.

## Spin Entropy and the Little-Group Representation

### Massive particles

For a massive particle the four-velocity is timelike and the little group is $SU(2)$; its irreducible representations are the spin representations, labelled by $s = 0,\tfrac12,1,\dots$, and the one-particle Hilbert space at fixed four-velocity is the carrier of the spin-$s$ representation. The entropy of a spin-$s$ state is a function on that carrier, invariant under the little group, and the orbit-space statement of the qubit case generalizes: the entropy is constant on the orbit of the state under the compact subgroup.

Two group-theoretic facts organise the interpretation. First, the mass and the spin label are the Casimir labels of the Poincaré group,
$$
P^2 = m^2c^2, \qquad -W^2 = m^2c^2\,s(s+1),
$$
with $W_{\imath}$ the Pauli–Lubanski vector; they label the irreducible representation, not the state. The label $s$ is the spin quantum number of the little-group representation. Second, the entropy is *not* a Casimir; it is a function on the representation space, constant on the little-group orbits. The pair $(m,s)$ says which representation a particle belongs to; the entropy is one invariant of the orbit within it that a given state occupies. The Lorentz group maps the representation to itself and the orbit to an orbit, and at sharp momentum it maps each orbit to itself, because the map is the $*$-unitary little-group action. This is the precise group-theoretic sense in which spin entropy is a frame-independent property of a momentum eigenstate.

### Massless particles and helicity

For a massless particle the four-momentum is null and the little group is the two-dimensional Euclidean group $E(2)$, whose finite-dimensional $*$-unitary representations are one-dimensional and labelled by the helicity. A helicity eigenstate has no internal entropy at all: the internal state space is one-dimensional, the entropy is zero, and a Lorentz transformation can only multiply the state by a phase, leaving the entropy zero. The polarization entropy of a massless particle is therefore identically zero for a helicity eigenstate, and any positive entropy in a massless state is entropy of a superposition of helicities, which the little group does not mix. This is the sharpest contrast with the massive case: the massive qubit has a one-parameter family of entropies, the massless helicity state has none.

### The entropy of the compact subgroup

The two cases can be stated together. The little group is a subgroup of the unit-norm group, and the entropy of a state is a function of the biquaternion norm, which is invariant under the **$*$-unitary** part of the group and only under it. The $*$-unitary part is $SU(2)$ for a massive particle and a phase group for a massless one; correspondingly, the spin entropy is a non-trivial function on the state space in the massive case and a trivial one in the massless case. The entropy therefore reflects the size of the compact part of the little group available to the state, which is the representation-theoretic content of the statement that spin entropy is a relativistic quantity: it is nontrivial because the massive little group is non-abelian.

## The Two Regimes of Frame Dependence

**Sharp momentum.** The spin entropy is a Lorentz invariant. The physical transformation is the $*$-unitary Wigner rotation, it preserves the biquaternion norm, and the entropy is a function of the biquaternion norm; the result is exact and holds for every rapidity and every boost direction.

**Uncertain momentum.** The spin entropy is frame-dependent, increasing under a boost by the dephasing produced by the branch-dependent Wigner rotations. The increase is bounded by one bit for a qubit, saturated in the ultrarelativistic limit, and equal to $h((1+\cos\alpha)/2)$ for a transverse spin in the symmetric two-branch configuration. It is invisible in the maximally mixed state, which is a fixed point of the unital channel.

**The contrast with the congruence.** The non-$*$-unitary congruence produces the opposite behaviour: it *decreases* the entropy of the maximally mixed state, from one bit towards zero, by scaling the trace and renormalizing. The contrast is the operational test that separates the two actions, and it can be stated in one sentence: a physical transformation of a state cannot rescale its trace and, being unital, cannot raise its purity, and the congruence does both; the physical transformation at sharp momentum is the $*$-unitary Wigner rotation, and at uncertain momentum it is the unital channel built from the Wigner rotations of the branches.

**What is invariant.** The entropy is invariant under $SU(2)$, under the $*$-unitary little group of the massive case, under the phase little group of the massless case, and along every orbit of these groups; it is invariant under the classical Lorentz action on the material sector (which does not touch the spin at all); and it is invariant under the physical action of the Lorentz group at sharp momentum. It is not invariant under the non-$*$-unitary congruence, which is not a state transformation, and it is not invariant under the physical action at uncertain momentum, which is a channel.

## The Entropy and the Biquaternion Norm

The single most compact statement of the article is that the spin entropy is a function of the algebra's biquaternion norm. For a state,
$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac14\bigl(1-|\vec s_{\Psi}|^2\bigr), \qquad
S(\tilde{Ϛ}_{\Psi}) = h\!\left(\frac{1+\sqrt{1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}}{2}\right),
$$
so the entropy is not an independent quantity attached to the state from outside; it is the binary entropy of the algebraic invariant $\langle\cdot\rangle_{\natural}$, read on the unit-weight slice. The Lorentz group is a group of norm-preserving congruences on the algebra, and its action on the entropy is therefore controlled entirely by what it does to the trace and to the biquaternion norm:

- the $*$-unitary subgroup preserves the trace as well, so the entropy is invariant;
- the unit-norm, non-$*$-unitary elements preserve the biquaternion norm but not the trace, so the entropy of the *normalized* element changes, and the direction of the change — purity increase — shows that the congruence is not a state transformation;
- the momentum-averaged channel replaces the single congruence by an average of $*$-unitary ones, restoring trace preservation and therefore making the change of entropy a genuine change of state, driven by the Wigner angles of the branches.

This is the whole content of the Lorentz group's action on spin entropy, and it is a statement about the biquaternion norm and the trace.

## Summary

The spin state of the qubit is $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$ with $|\vec s_{\Psi}|\leq1$, and its von Neumann entropy is
$$
\boxed{\ S(\tilde{Ϛ}_{\Psi}) = h\!\left(\frac{1+|\vec s_{\Psi}|}{2}\right) = h\!\left(\frac{1+\sqrt{1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}}{2}\right)\ },
\qquad h(p) = -p\log_2 p - (1-p)\log_2(1-p),
$$
a function of the algebra's biquaternion norm alone. It vanishes on the pure states, where $N = 0$, and equals one bit on the maximally mixed state, where $N = \tfrac14$.

The entropy is invariant under the compact subgroup, because $\langle\tilde{U}\tilde{Ϛ}_{\Psi}\tilde{U}^{*}\rangle_{\natural} = \langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$ for every $*$-unitary $\tilde Q$, and it is a complete invariant of the $SU(2)$ orbit: the quotient of the state space by the little group is the interval of radii, and the entropy is a bijection from it onto $[0,1]$ bit. It is invariant under the physical Lorentz action at sharp momentum, which is the $*$-unitary Wigner rotation $\tilde{Ϛ}_{\Psi}\mapsto\tilde U_{\mathrm{Wig}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig}}^{*}$, and it is not invariant under the non-$*$-unitary congruence $\tilde{Ϛ}_{\Psi}\mapsto\tilde U_{\mathrm{lor}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*}$, which preserves the unnormalized biquaternion norm but not the trace and carries the maximally mixed state to $\vec s_{\Psi} = \tanh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b}$ with entropy $h((1+\tanh\theta_{\mathrm{rpd}})/2)$ — an increase of purity, and therefore a proof that the congruence is not a state transformation.

At uncertain momentum the boost acts by the unital mixed-$*$-unitary channel $\tilde{Ϛ}_{\Psi}\mapsto\sum_iw_i\tilde U_{\mathrm{Wig},i}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig},i}^{*}$; the maximally mixed state is a fixed point, and a transverse spin is dephased by the Wigner angle, its entropy becoming $h((1+\cos\alpha)/2)$. For a particle of speed $0.5c$ at transverse momentum the entropy is $0.039902$, $0.112969$, $0.242196$, $0.309540$, and $0.348220$ at rapidities $0.5$, $1$, $2$, $3$, and $5$, saturating at $h((1+\sqrt{1-v^2/c^2})/2) = 0.354578$. The increase is bounded by one bit and saturates only in the ultrarelativistic limit.

For a massive particle the little group is $SU(2)$, the Casimir labels are $(m,s)$, and the entropy is a function on the representation space, constant on the little-group orbits: the pair $(m,s)$ names the representation and the entropy is constant on each orbit within it. For a massless particle the little group is $E(2)$, the internal space of a helicity eigenstate is one-dimensional, and the spin entropy is identically zero. The entropy is a relativistic quantity because the massive little group is non-abelian, and it is frame-independent exactly when the momentum is sharp.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$ | Spin state, Bloch vector $\vec s_{\Psi}$, $|\vec s_{\Psi}|\leq1$ |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm, multiplicative |
| $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac14(1-|\vec s_{\Psi}|^2)$ | Biquaternion norm of a state |
| $h(p) = -p\log_2p-(1-p)\log_2(1-p)$ | Binary entropy |
| $S(\tilde{Ϛ}_{\Psi}) = h((1+|\vec s_{\Psi}|)/2)$ | Spin entropy, in bits |
| $S = h((1+\sqrt{1-4N})/2)$ | Entropy as a function of the biquaternion norm |
| $\tilde{S}_{\Psi,k} =\frac{h}{4\pi}i\vec e_{\imath}$ | Spin operators |
| $\tilde U_{\mathrm{Wig}}(\tilde U_{\mathrm{lor}},\tilde V_{\Phi})\in SU(2)$ | Wigner rotation |
| $\tilde{Ϛ}_{\Psi}\mapsto\tilde U_{\mathrm{Wig}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig}}^{*}$ | Physical spin action, entropy-preserving |
| $\tilde{Ϛ}_{\Psi}\mapsto\tilde U_{\mathrm{lor}}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{lor}}{}^{*}$ | Congruence, trace-changing, not a state map |
| $\vec s_{\Psi} = \tanh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b}$ | Image of the maximally mixed state under the congruence |
| $\sum_iw_i\tilde U_{\mathrm{Wig},i}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm{Wig},i}^{*}$ | Channel at uncertain momentum, unital |
| $\alpha$ | Wigner angle |
| $h((1+\cos\alpha)/2)$ | Dephased transverse-spin entropy |
| $(m,s)$, $P^2$, $-W^2$ | Poincaré Casimir labels |
| $SU(2)$ / $E(2)$ | Massive / massless little group |

## Further Reading

- E. P. Wigner, "On unitary representations of the inhomogeneous Lorentz group," *Annals of Mathematics* **40** (1939) 149–204, for the little groups and the Casimir classification.
- Eugene P. Wigner, "Relativistic invariance and quantum phenomena," *Reviews of Modern Physics* **29** (1957) 255–268, for the physical interpretation of the little group and its representations.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the one-particle representations, the Pauli–Lubanski vector, and the little-group construction.
- Asher Peres, Petra F. Scudo, and Daniel R. Terno, "Quantum entropy and special relativity," *Physical Review Letters* **88** (2002) 230402, for the frame dependence of the reduced spin entropy.
- Asher Peres and Daniel R. Terno, "Quantum information and relativity theory," *Reviews of Modern Physics* **76** (2004) 93–123, for the relativistic quantum-information setting.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the von Neumann entropy, the Bloch ball, and the qubit state space.
- Ingemar Bengtsson and Karol Życzkowski, *Geometry of Quantum States* (Cambridge, 2006), for the geometry of the state space, its symmetry groups, and the orbit structure.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor description of the Lorentz group and its compact subgroup.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the structure of the spinor representation and its invariant forms.
