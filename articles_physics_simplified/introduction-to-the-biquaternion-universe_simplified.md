# __Introduction to the Biquaternion Universe (simplified)__

----> <a href="../articles_physics/introduction-to-the-biquaternion-universe.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ (the complexification of the quaternions $\mathbb{H}$ over the reals $\mathbb{R}$) is the common space of Material Physics, Relativity and quantum physics: its anti-Hermitian subspace $\mathbb{B}_{\Phi}$ (the material sector) carries the four-vectors of Relativity and the action layer of Material Physics, its Hermitian subspace $\mathbb{B}_{\Psi}$ (the informational sector) carries the operator algebra of quantum physics, and the Lorentz group is the unit-norm isometry condition on the full algebra and acts on both sectors.

**The chain has one home.** The passage from one declared direction to the oriented orthonormal basis and the basis of the two projectors is stated once in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this introduction names it and does not restate it.

## The Load-Bearing Ideas

### One algebra, two sectors

The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is an eight-dimensional real space. At each point of the curved universe the complexified tangent space is a copy of it — the base being a manifold with a metric is adopted rather than derived, since the algebra supplies the copy at a point and nothing in it selects a metric on the base — and a point of that copy is one biquaternionic coordinate

$$
\tilde{Q} = Q_t e_t + \vec Q = Q_t e_t + Q_x \vec e_x + Q_y \vec e_y + Q_z \vec e_z,
$$

with $e_t=1$ (the real unit) and $\vec e_x,\vec e_y,\vec e_z$ (the three quaternion units), and with four complex coefficients $Q_{\imath}$ (the coefficient on each unit, $\imath=t,x,y,z$). Writing each coefficient as a real part plus $i$ times a real part,

$$
Q_t = q_t + iq'_t, \quad Q_x = q_x + iq'_x, \quad Q_y = q_y + iq'_y, \quad Q_z = q_z + iq'_z,
$$

replaces four complex coefficients by eight real parameters: $q_{\imath}$ (the real part, on $e_{\imath}$) and $q'_{\imath}$ (the imaginary part, on $ie_{\imath}$), with $i$ the scalar imaginary, $i^2=-1$. The algebra splits into two complementary four-dimensional real subspaces, $\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}$: $\mathbb{B}_{\Phi}$ (the anti-Hermitian subspace, fixed by the anti-Hermitian conjugation $\flat=-{}^{*}$, where ${}^{*}$ is Hermitian conjugation and $\flat$ is minus it) and $\mathbb{B}_{\Psi}$ (the Hermitian subspace, fixed by ${}^{*}$). Equivalently ${}^{*}$ has eigenvalue $-1$ on $\mathbb{B}_{\Phi}$ and $+1$ on $\mathbb{B}_{\Psi}$. The eight parameters split four and four, and no coefficient is idle: each carries one coordinate of each sector at once.

### The material sector carries the four-vectors

Written in its four real parameters, a material element is

$$
\tilde Q_\Phi = i q'_t\,e_t + \vec Q_\Phi = i q'_t\,e_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z \in \mathbb{B}_{\Phi},
$$

with $q'_t$ (the material temporal coordinate, a length) and $\vec Q_\Phi$ (the material space). Its coordinates are $(i q'_t,q_x,q_y,q_z)$: three real spatial directions and one imaginary temporal direction. It is the home of the four-vectors of relativistic physics — position, velocity, momentum, force, potential, current — and of the action layer of Material Physics, the forces and Lagrangians built from those elements. The proper orthochronous Lorentz group $SO_{+}(1,3)$ (the connected Lorentz group with time orientation) is realized through its double cover $SL(2,\mathbb{C})$ (the complex special linear group in two dimensions), which is exactly the group of biquaternions of unit norm,

$$
SL(2,\mathbb{C}) \;\cong\; \{\tilde U_{\mathrm{lor}} \in \mathbb{B} : \tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural} = e_t\},
$$

with $\tilde U_{\mathrm{lor}}$ (the Lorentz rotor) and ${}^{\natural}$ (the quaternion conjugate: it reverses the quaternion units and leaves the complex coefficients untouched). The group acts on the material sector by the rotor conjugation

$$
\tilde Q_\Phi \;\longmapsto\; \tilde U_{\mathrm{lor}}\,\tilde Q_\Phi\,\tilde U_{\mathrm{lor}}{}^{*}.
$$

The group lives in the full algebra $\mathbb{B}$, because $\mathbb{B}_{\Phi}$ is not closed under multiplication and cannot carry a group structure; the four-vectors it acts on live in $\mathbb{B}_{\Phi}$. The unit-norm condition is imposed on the full $\mathbb{B}$, and the same rotor acts on $\mathbb{B}_{\Psi}$ by congruence: a rotation is a channel, while a boost preserves the cone and the biquaternion norm and moves the state off the trace-one slice, a frame change rather than a channel.

### The informational sector carries the state and observable content

Written in its four real parameters, an informational element is

$$
\tilde Q_\Psi = q_t\,e_t + i\vec Q_\Psi = q_t\,e_t + i\bigl(q'_x\vec e_x + q'_y\vec e_y + q'_z\vec e_z\bigr) \in \mathbb{B}_{\Psi},
$$

with $q_t$ (the informational temporal coordinate, a length) and $\vec Q_\Psi$ (the informational space). Its coordinates are $(q_t,i q'_x,i q'_y,i q'_z)$: three imaginary spatial directions and one real temporal direction. It is exactly the Hermitian part of the operator algebra of a two-state quantum system: its elements are the observables, and they generate the full matrix algebra. The sector is a real vector space and not a subalgebra: the product of two Hermitian elements is Hermitian exactly when they commute, and only its symmetric half stays in the sector. The operator product is therefore taken with a conjugation on one factor, not as a multiplication internal to $\mathbb{B}_{\Psi}$. The elements are the observables, with two outcomes $q_t \pm \lvert\vec Q_\Psi\rvert$, so $q_t$ is their mean and $\vec Q_\Psi$ fixes their half-splitting. The idempotents $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac{1}{2}(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac{1}{2}(e_t- i\vec u)$, with $\vec u$ a unit pure real quaternion, are the pure states, parametrizing the Bloch sphere $S^2$ (the sphere of pure qubit states). The positive elements $\tilde{Ϛ}_{\Psi}=\tfrac{1}{2}(e_t+i\vec s_{\Psi})$, with $\lvert\vec s_{\Psi}\rvert\le 1$ (the Bloch vector) and normalisation $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$, are the mixed states (trace one in the $2\times2$ image), parametrizing the Bloch ball (the ball of mixed qubit states). The two-sided operation $\tilde{Ϛ}_{\Psi}\mapsto\tilde Q_{\mathrm{id}}\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}}/\langle\tilde Q_{\mathrm{id}}\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}},e_t\rangle_{*}$ is the projective measurement and state update, whose denominator is $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}})$ in the $2\times2$ reading, with $\mathrm{Sc}$ the scalar part. The $*$-unitary elements of $\mathbb{B}$, acting by $\tilde{Ϛ}_{\Psi}\mapsto\tilde Q\tilde{Ϛ}_{\Psi}\tilde Q^{*}$, give the reversible evolution.

The distinction between reversible evolution and irreversible measurement is a property of the acting element, $*$-unitary against idempotent, not an additional postulate. The name "informational" reflects that content, and claims nothing about entropy. That $\mathbb{B}_{\Psi}$ carries the state and observable apparatus does not make the quantum object informational only: the quantum object is a full biquaternion, and the Dirac field has both sector parts.

### One element, two readings

Every element splits as $\tilde Q=\tilde Q_\Psi+\tilde Q_\Phi$. Read on its material part, it is a spacetime event, and its informational part supplies its internal label; read on its informational part, it is an event of the informational sector, and its material part supplies its spacetime label. That is why one element of $\mathbb{B}$ serves both as a four-vector and as a state. The same eight coordinates carry two forms, and the two forms are distinct objects on the same coordinates: the biquaternion norm

$$
\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2
$$

is the interval on $\mathbb{B}_{\Phi}$, with one negative direction there, while the Hermitian form

$$
\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*} = \sum_{\imath} Q_{1\imath}\overline{Q_{2\imath}}
$$

is the positive-definite probability weight on $\mathbb{B}_{\Psi}$, where the bar conjugates each complex coefficient and leaves the quaternion basis untouched. Multiplication by $i$ exchanges the two sectors.

### The evidence is structural, not empirical

That $\mathbb{B}_{\Phi}$ is the material sector carrying the four-vectors of Relativity, and that $\mathbb{B}_{\Psi}$ carries the operator algebra of quantum physics, is established mathematics. The reading of $\mathbb{B}_{\Phi}$ as the home of the action layer of Material Physics is an interpretation built on that algebra. That nature uses this structure is the hypothesis of the programme. The evidence currently available is structural rather than empirical: the same algebra naturally contains both frameworks, together with relationships between them that become visible only in a common algebraic language. The framework is a research programme, not a finished theory, and it has no empirical contact yet.

## The Two Sectors Side by Side

| | Material sector $\mathbb{B}_{\Phi}$ | Informational sector $\mathbb{B}_{\Psi}$ |
|---|---|---|
| Fixed by | $\flat=-{}^{*}$, equivalently ${}^{*}$ eigenvalue $-1$ | ${}^{*}$, equivalently ${}^{*}$ eigenvalue $+1$ |
| Coordinates | $(i q'_t,q_x,q_y,q_z)$: three real space directions, one imaginary time direction | $(q_t,i q'_x,i q'_y,i q'_z)$: three imaginary space directions, one real time direction |
| Form | norm $\langle\tilde{Q}\rangle_{\natural}=\sum_{\imath}Q_{\imath}^2$, one negative direction | Hermitian form $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}=\sum_{\imath}Q_{1\imath}\overline{Q_{2\imath}}$, positive definite |
| Carries | four-vectors (position, velocity, momentum, force, potential, current) and the action layer of Material Physics built on them | observables, states and measurement operators of a qubit |
| Group or operation | the Lorentz group (unit-norm elements of the full algebra) acts on this sector by congruence | the same Lorentz congruence acts here; only its $*$-unitary part is a channel, while a boost is a frame change |
| Not | not closed under multiplication, so it cannot carry a group | not a subalgebra; the product of two Hermitian elements is Hermitian only when they commute |

## Object and Reading

The object is the algebra: the eight real coordinates, the four-and-four split, the norm, the Hermitian form, the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$ (the coefficient tuple of the norm, the identity in every frame), and the unit-norm rotors that form $SL(2,\mathbb{C})$. These are fixed by the algebra.

The reading is the further step: calling one half material and the other informational, calling one direction time, and identifying a physical quantity with an element. That identification is an interpretation, not a result of the algebra. It rests on the premise that a physical quantity has a real value, and that premise is imported rather than proved by the algebra; the quantity itself is a material element of $\mathbb{B}_{\Phi}$, and the real value is the eigenvalue of its Hermitian representative $iA\in\mathbb{B}_{\Psi}$.

The local scale belongs to the reading as well. The identification of which direction is real and which is imaginary is the same in every tangent copy; what is local is the unit of the temporal axis, set by the local speed of light $c=1/\sqrt{\epsilon\mu}$ (with $\epsilon$ and $\mu$ the local permittivity and permeability). Since the coefficients are lengths, no factor of $c$ stands between the parameters: $c$ appears in the conversion $t=q'_t/c$ and in the numbers a clock and a ruler report.

Two readings of the whole are worth separating. Read as invariance, a change of the local complex structure moves the interval and the composition and leaves the probability form, the calibration and the zero-divisor cone where they were. Read in time, the two sectors are two clocks reading one hand: the material time and the informational time are the two projections of one central coordinate, so each sector's time is read against the phase of the other.

## What the Framework Does Not Claim

- It does not alter the established predictions of relativity or quantum physics. It is not a modification of either.
- It does not claim that the sector identification is an algebra result. The identification is an interpretation, and it rests on the imported premise that a physical quantity has a real value.
- It does not claim that "informational" means entropy. The name reflects the operator content and nothing more.
- It does not claim empirical separation from standard physics. Every quantity the algebra fixes is fixed identically by the standard theory; the framework is reproduced by every experiment and tested by none.
- It does not claim to be finished. Six questions follow, none closed: the physical reality of the structure, the coupling between the sectors, the many-qubit and field-theoretic extension, the relativistic quantum theory for one particle and free field only, the curved-spacetime kinematics without dynamics, and the absent empirical contact.
- On the coupling between the sectors it records the structural reason no cross-sector dynamics is written: the material sector is where the forces and the Lagrangian live and the informational sector is where the states, observables and the Born weight live, not a second set of fields to couple to — the second sector is not a second particle. What crosses the split is shared algebraic structure (the Lorentz group acting on both, the N-null cone read twice, the conjugations, the four conservation laws), not a force; an inserted sector-mixing coupling would carry an undetermined strength.
- It does not construct the bundle of algebras. The tangent copies are indexed by points of the base, and the bundle, its structure group and its connection are constructed in *The Algebra Bundle over a Curved Base*.

## Numbers Kept From the Original

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| Quantity | Value in the original |
|---|---|
| Algebra | $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ (the $2\times2$ complex matrices), eight real dimensions |
| Sectors | two four-dimensional real subspaces, $\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}$ |
| Coefficients | four complex $Q_{\imath}=q_{\imath}+iq'_{\imath}$; eight real parameters; four-and-four split |
| Signs | ${}^{*}$ eigenvalue $+1$ on $\mathbb{B}_{\Psi}$ and $-1$ on $\mathbb{B}_{\Phi}$; $\flat=-{}^{*}$; $i^2=-1$ |
| Coordinates | material: three real spatial and one imaginary temporal; informational: three imaginary spatial and one real temporal |
| Unit metric | $\delta_{\imath\jmath}=(1,1,1,1)$; the interval has one negative direction on the material sector |
| Module | $S=\mathbb{C}^2$ (the defining module, the carrier of one qubit); $n$ qubits are $S^{\otimes n}=\mathbb{C}^{2^n}$ with algebra $M_{2^n}(\mathbb{C})$ (the complex matrices of size $2^n$); the biquaternion algebra is the $n=1$ case and never again |
| Observables | the $2\times2$ Hermitian matrices; outcomes $h_t\pm\lvert\vec h_\Psi\rvert$; mean $h_t$; half-splitting fixed by $\vec h_\Psi$ |
| States | pure $\tilde Q_{\mathrm{id}}=\tfrac12(e_t\pm i\vec u)$; mixed $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $\lvert\vec s_{\Psi}\rvert\le1$, normalised $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$; measurement denominator $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}})$ |
| Products | four: $\tilde Q_1\tilde Q_2$, $\tilde Q_1^{\natural}\tilde Q_2$, $\tilde Q_1\tilde Q_2^{*}$, $\tilde Q_1^{\natural}\tilde Q_2^{*}$; twelve in all once each is split into symmetric and antisymmetric halves |
| Lorentz | $SO_{+}(1,3)$ through $SL(2,\mathbb{C})=\{\tilde U_{\mathrm{lor}}:\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t\}$; the same rotor acts on both sectors, on $\mathbb{B}_{\Phi}$ as $\tilde Q_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde Q_\Phi\tilde U_{\mathrm{lor}}{}^{*}$ |
| Light speed | $c=1/\sqrt{\epsilon\mu}$ local; $c_0=1$ in vacuum; $t=q'_t/c$ |
| Primordial Model | fifteen anti-Hermitian derivations of the sixteen-dimensional Hermitian part, which is $\mathfrak{su}(4)$ (the Lie algebra of $\mathrm{SU}(4)$); operators $M_4(\mathbb{C})$ (the $4\times4$ complex matrices); rank three; breaking spectrum $0^9\oplus(-4i)^3\oplus(+4i)^3$; nine generators massless, six acquire $M^2=32v^2$ with $v$ the array-level vacuum magnitude; the leptoquark sextet is pushed past $8.17\times10^{-15}$; rank $3\to3$ with residual $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ (colour and baryon-minus-lepton groups), then $3\to5$ when $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ (the left and right weak groups) arrives |
| Thermal | Gibbs state $\tfrac12(e_t+i\tanh\Theta\,\vec u_B)$, a diameter of the Bloch ball of radius $\tanh\Theta$, with $\Theta$ the thermal rapidity and $\vec u_B$ the thermal direction |
| Quaternionic quantum theory | five limits; three removed; the fourth survives only as $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}\cong M_4(\mathbb{C})\neq\mathbb{B}$ (the $4\times4$ complex matrices against $\mathbb{B}$); the fifth, the forced complex structure, is adopted and proved |
| Open counts | six open questions; none of the nineteen Standard Model parameters is fixed; $a=\alpha_u$ (the anomalous moment, with $2\pi\alpha_u$ the fine-structure constant) is transcribed, not derived; a two-qubit tensor square is twice the determinant of the coefficient array, whose modulus is the concurrence |
| Maps between sectors | two: multiplication by $i$; the square $\tilde Q_\Phi^{\natural}\tilde Q_\Phi=\langle\tilde Q_\Phi\rangle_{\natural}e_t$ |
| Sector times | two: the material time and the informational time, read as thermodynamics |

## Five-Sentence Summary

1. The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is the common space of Material Physics, Relativity and quantum physics: its anti-Hermitian subspace $\mathbb{B}_{\Phi}$ carries the four-vectors and the material action layer, its Hermitian subspace $\mathbb{B}_{\Psi}$ carries the operator algebra, and the Lorentz group is the norm-one isometry condition on the whole algebra and acts on both sectors.
2. One element carries eight real parameters split four and four: $\mathbb{B}_{\Phi}$ takes $(i q'_t,q_x,q_y,q_z)$ and $\mathbb{B}_{\Psi}$ takes $(q_t,i q'_x,i q'_y,i q'_z)$, and multiplication by $i$ exchanges the sectors.
3. The material sector's norm $\langle\tilde{Q}\rangle_{\natural}$ is the interval with one negative direction; the unit-norm rotors form $SL(2,\mathbb{C})$ and act on both sectors, only the rotation part being $*$-unitary on $\mathbb{B}_{\Psi}$, while a boost is a frame change, not a channel.
4. The informational sector's Hermitian form is the positive-definite probability weight; its Hermitian elements are the observables, its idempotents the pure states, its positive elements the mixed states, and measurement and reversible evolution are properties of the acting element.
5. The algebraic identifications are established mathematics, while the claim that nature uses this structure is a hypothesis: the framework is a research programme with no empirical contact yet, and it fixes none of the nineteen Standard Model parameters.

## One-Sentence Version

The biquaternion algebra is the common space of Material Physics, Relativity and quantum physics: one eight-real-parameter element reads as a material four-vector and as an informational state; the two sectors carry the interval and the state/observable algebra, and the Lorentz group is the norm-one isometry condition of the whole algebra acting on both.

## What This Simplification Omits

- The derivations and the pointers to companion articles on quantum physics, the four products, the Born rule, decoherence, the sector map and the multi-qubit extension.
- The discussion of the four products and their twelve symmetric and antisymmetric halves.
- The vacuum-limit discussion of the local speed of light and the comparison with a local metric.
- The detailed development of the two interpretations (invariance and time) and the four further readings (amplitude, state preparation, cross-sector coupling by the square, one locus two lists).
- The two further classifications: the reality condition that fixes a particle type, and the split of the internal symmetry into a compact part and a non-compact part.
- The non-exhaustive catalogue of New Results with its status words: the Two Sectors; the Primordial Model; the Vacuum Restructuring; the Lorentz action on the informational sector; the Excitation Ladder Theory of Flavour; thermality, renormalization group and Matsubara constructions without the Wick rotation; the improvement over quaternionic quantum mechanics; and the multi-qubit extension.
- The full Status and Open Questions prose, the Summary of Notation table, and Further Reading.

The numbers from those sections are kept in the table above. What the reader does not get is the derivations, the readings, the status arguments and the bibliographic references.
