# __AI Physics Review (simplified)__

----> <a href="../articles_physics/ai-physics-review.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ (the complexification of the quaternions over the reals) already contains the formal structures of Material Physics, Relativity and quantum physics: its anti-Hermitian subspace $\mathbb{B}_{\Phi}$ (the material sector) carries the four-vectors and the interval on which the forces of Material Physics are built, its Hermitian subspace $\mathbb{B}_{\Psi}$ (the informational sector) carries states, observables and probabilities, and the Lorentz group is the unit-norm isometry condition on the full algebra and acts on both sectors; multiplication by the central scalar imaginary $i$ (with $i^{2}=-1$) exchanges the two.

**The chain is quoted and not derived.** Every idempotent and nilpotent quoted below from the literature is placed by the reader through the passage stated once in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this review adds no reading of its own.

## The Load-Bearing Ideas

### 1. One algebra, two sectors

$\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is an eight-real-dimensional algebra, associative, complex, and not a division algebra: it has zero divisors. An element is

$$
\tilde Q = Q_t e_t + Q_x \vec e_x + Q_y \vec e_y + Q_z \vec e_z,
$$

with $e_t=1$ (the real unit), $\vec e_x,\vec e_y,\vec e_z$ (the three quaternion units, each squaring to $-e_t$), and four complex coefficients $Q_{\imath}=q_{\imath}+iq'_{\imath}$ ($q_{\imath}$ the real part, $q'_{\imath}$ the imaginary part; the prime is bookkeeping for the slot carrying $i$, not a physical label). Hermitian conjugation ${}^{*}$ (coefficient-wise complex conjugate, with the three vector coefficients negated) has two fixed spaces,

$$
\mathbb{B}_{\Phi}=\{i r'_t e_t + r_x \vec e_x + r_y \vec e_y + r_z \vec e_z\}, \qquad \mathbb{B}_{\Psi}=\{h_t e_t + i(h'_x \vec e_x + h'_y \vec e_y + h'_z \vec e_z)\},
$$

with all coefficients real. Each is four-real-dimensional, they meet only at $0$, they span the algebra, and $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$. The labelling is the opposite of what a reader expects: the anti-Hermitian half is the material one.

### 2. The material sector carries the four-vectors and the interval because its norm is multiplicative and Lorentzian

The quaternionic form is $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$, with ${}^{\natural}$ the quaternion conjugation and $\mathrm{Sc}$ the scalar part (the coefficient of $e_t$). Its diagonal is the biquaternion norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$. On the material sector, with $\tilde R_{\Phi}=i r'_t e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$,

$$
\langle\tilde R_{\Phi}\rangle_{\natural}=-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2},
$$

a real form of inertia $(3,1)$ — three plus signs, one minus. The minus is not assumed: the norm itself has four plus signs, and the minus appears only because the temporal coefficient is imaginary, from $i^{2}=-1$ alone. The norm multiplies, so its unit elements form a group: $\langle\tilde U\rangle_{\natural}=1$ is $SL(2,\mathbb{C})$ (the $2\times2$ complex matrices of determinant one), acting by $\tilde R_{\Phi}\mapsto\tilde U\tilde R_{\Phi}\tilde U^{*}$, and this is the double cover of $SO_{+}(1,3)$ (the proper orthochronous Lorentz group). It is the one place where the framework produces a physical symmetry group rather than naming one, and it is exactly the operator group: $G/\{\pm e_t\}\cong SO_{+}(1,3)$, of dimension six. The zero set of the norm is the light cone, and its nonzero points are the zero divisors: $3ie_t+\vec e_x+2\vec e_y+2\vec e_z$ has $-9+1+4+4=0$. Rotations are the bracket, $[\tilde R_{\Phi,1},\tilde R_{\Phi,2}]=2\,\vec r_{\Phi,1}\times\vec r_{\Phi,2}$, so $\mathbb{B}_{\Phi}\cong\mathfrak{u}(2)$ as a Lie algebra. What the sector does not supply by itself: no scale, no preferred time direction, no *distinguished* Hamiltonian (the sector is the carrier an imported Hamiltonian inhabits), no equation of motion. The group is not sector-specific: the same rotor acts on $\mathbb{B}_{\Psi}$ by congruence, and a boost is a frame change, not a channel.

### 3. The informational sector carries the state and Born weight because only Hermitian elements have real spectra and a positive cone

Under the fixed matrix representation $\mathsf{M}_2$ (the map to $2\times2$ complex matrices with $\mathsf{M}_2(e_t)=I_2$ and the three vector units sent to $-i$ times the Pauli matrices), $\mathsf{M}_2(\mathbb{B}_{\Psi})$ is exactly the Hermitian $2\times2$ matrices, and $\mathsf{M}_2(\mathbb{B}_{\Phi})$ the anti-Hermitian ones. Hermitian elements have real eigenvalues, a spectral decomposition and a positive cone; anti-Hermitian ones have purely imaginary spectra and no positive cone. A reading must be a real number and a state must be positive, so both the observable and the state must live in $\mathbb{B}_{\Psi}$; the observable is the informational reading $iA$ of the material element $A\in\mathbb{B}_{\Phi}$ (the Hermitian representative), and the readings are its eigenvalues. This single fact fixes the assignment of the sectors.

An informational element is $\tilde H_\Psi=h_t e_t+i\vec h_{\Psi}$, with spectrum $h_t\pm\lvert\vec h_{\Psi}\rvert$. The pure states are the algebra's own idempotents $\tilde Q_{\mathrm{id}}=\tfrac12(e_t\pm i\vec u)$, null in the norm ($\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=0$) and parametrising the Bloch sphere; the mixed states are $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $\lvert\vec s_{\Psi}\rvert\le1$ (the Bloch vector), positivity being $\det\mathsf{M}_2(\tilde{Ϛ}_{\Psi})=(1-\lvert\vec s_{\Psi}\rvert^{2})/4\ge0$, which is the Bloch ball. A state is normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$, that is $\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=\tfrac12$. The Hermitian form

$$
\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=\sum_{\imath}Q_{1\imath}\bar Q_{2\imath}
$$

is positive definite on the whole algebra, of inertia $(4,0)$, and it does not multiply — exactly what a probability needs. The Born weight of an outcome with effect $\tilde H_{\Psi}$ is

$$
p=\frac{\langle\tilde{Ϛ}_{\Psi},\tilde H_{\Psi}\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}}=h_t+\vec s_{\Psi}\cdot\vec h_{\Psi}.
$$

The product of two Hermitian elements is Hermitian exactly when they commute; their commutator is anti-Hermitian, so $i$ times it is again an observable — the quantum pattern. $\mathbb{B}_{\Psi}$ closes under the anticommutator and not the product: a Jordan algebra, with the Lie algebra in the other sector.

### 4. One operation serves as Lorentz transformation, evolution and measurement

A single formula acts on the algebra, $\Gamma_{\tilde Q_1}(\tilde Q_2)=\tilde Q_1\tilde Q_2\tilde Q_1^{*}$, and it preserves each sector and preserves the biquaternion norm whenever $\langle\tilde Q_1\rangle_{\natural}=1$. The three physical operations are distinguished only by which normalisation the acting element is given.

| Condition on $\tilde Q_1$ | Operation | Group |
|---|---|---|
| $\tilde Q_1\tilde Q_1^{\natural}=e_t$ (unit norm) | Lorentz transformation of $\mathbb{B}_{\Phi}$ | $SL(2,\mathbb{C})$, the double cover of the proper Lorentz group |
| $\tilde Q_1\tilde Q_1^{*}=e_t$ ($*$-unitary) | evolution of a state | $\mathrm{U}(2)$ |
| $\tilde Q_1^{2}=\tilde Q_1=\tilde Q_1^{*}$ (idempotent) | measurement update | no group: the map is not invertible |

So the reversible and the irreversible are one algebraic operation under two normalisations, and measurement differs from evolution by a property of the acting element — it is not invertible — rather than by a separate axiom. The same conjugation fixes two numbers of whatever it acts on — the doubled scalar part $2\,\mathrm{Sc}$ and the biquaternion norm $\langle\cdot\rangle_{\natural}$, the sum and the product of the eigenvalues. Read once per sector, that is four conservation laws:

- On $\mathbb{B}_{\Phi}$: $2\,\mathrm{Sc}$ is energy, $E=-i\,\mathrm{Sc}\,\tilde P_{\Phi}$ for $\tilde P_{\Phi}=iE e_t+\vec p$; the norm is mass, $\langle\tilde P_{\Phi}\rangle_{\natural}=-E^{2}+p^{2}=-m^{2}$.
- On $\mathbb{B}_{\Psi}$: $2\,\mathrm{Sc}$ is normalisation, $2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}=1$; the norm is information, $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$, and the von Neumann entropy is a function of that norm alone, $S=h\bigl(\tfrac{1+\sqrt{1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}}{2}\bigr)$, with $h$ the binary entropy.

Conservation is not invariance. A $*$-unitary flow fixes both numbers. A boost does not: it is Hermitian and of unit norm, not $*$-unitary, so it fixes the norm and moves the doubled scalar part, $E=m\cosh\theta_{\mathrm{rap}}$ (with $\theta_{\mathrm{rap}}$ the rapidity). Energy is therefore conserved and frame-dependent; mass is conserved and frame-independent. The slogan "energy equals mass plus information" is exact as a duality of readings and false as an additive decomposition; the exact additive split is rest energy plus kinetic energy, $E=m+T$.

### 5. A boost moves the reading and leaves the invariant

Both Lorentz families act on a state by the congruence $\tilde{Ϛ}_{\Psi}\mapsto\tilde U\tilde{Ϛ}_{\Psi}\tilde U^{*}$, but they differ in the acting element. The boost factor $\tilde U_{\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ is Hermitian, an element of $\mathbb{B}_{\Psi}$ itself, of unit biquaternion norm and not $*$-unitary. The rotation factor $\tilde u_{\mathrm r}=\cos\tfrac{\theta_{\mathrm{rot}}}{2}e_t+\sin\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ is a real quaternion, hence $*$-unitary. The elements that are both are the real quaternions of unit norm: $\mathrm{U}(2)\cap SL(2,\mathbb{C})=\mathrm{SU}(2)$. So the rotations are the intersection of the quantum group and the Lorentz group, and the boosts lie outside it.

Both preserve Hermiticity, positivity, the cone and the norm; the boost does not preserve the normalisation slice. Its image has scalar part $\tfrac12(\cosh\theta_{\mathrm{rap}}+s_{\Psi\parallel}\sinh\theta_{\mathrm{rap}})$, with $s_{\Psi\parallel}$ the component of the Bloch vector along the boost, so the image is a point of the cone and not a state. Reading it as a state is a projection, and the number it discards is the weight. After that projection the read impurity is $N'=N/(\cosh\theta_{\mathrm{rap}}+s_{\Psi\parallel}\sinh\theta_{\mathrm{rap}})^{2}$, with $N=\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$ the object's impurity; the maximally mixed state ($s_{\Psi\parallel}=0$, $N=\tfrac14$) reads a Bloch radius $\lvert\vec s_{\Psi}\rvert'=\tanh\theta_{\mathrm{rap}}$, and along a thermal axis the read impurity is $\tfrac14\operatorname{sech}^{2}(\Theta-\theta_{\mathrm{rap}})$, maximal at $\theta_{\mathrm{rap}}=\Theta$ and reading one bit. Rotations are channels and boosts are not. Entanglement follows the same split: the antisymmetric bilinear pairing of two spinors is exactly invariant under a boost, and every probability, radius, purity and entropy is a ratio of scalar parts, so frame dependence enters through the normalisation and only through it.

### 6. Thermality needs no Wick rotation

The Gibbs state $\tilde{Ϛ}_{\Psi}(\beta)=e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}/\operatorname{tr}e^{-\beta\tilde H_{\Psi,\mathrm{ham}}}$ is the congruence of $\tfrac12e_t$ by a positive Hermitian element, renormalised: the thermal family is a diameter of the Bloch ball from its centre to its boundary. With $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ (the thermal rapidity), the radius is $\lvert\vec s_{\Psi}\rvert=\tanh\Theta$ and the impurity $N=\tfrac14\operatorname{sech}^{2}\Theta$. Curie's law is the linear term, $\lvert\vec s_{\Psi}\rvert\simeq\Theta$ with relative error $\Theta^{2}/3$, and the susceptibility is the impurity up to a factor, $\chi/\beta=4N$ exactly. The parameter $\Theta$ is additive and a boost translates it: $\Theta\mapsto\Theta-\theta_{\mathrm{rap}}$, that is $\beta\mapsto\beta-\theta_{\mathrm{rap}}/\lvert\vec h_{\Psi}\rvert$, exactly, passing through infinite temperature into negative temperature; $T=0$ sits at infinite rapidity, which is why the limit is unattainable. The Matsubara continuation $\beta\mapsto i\tau$ is stated and not asked to do work: the radius, the impurity, the addition law and Curie's law are carried by the Hermitian form and the cone, which are in the algebra before any continuation. The Gibbs path is not distinguished as an orbit — the congruence is transitive on the interior — but by being the transversal to the unitary orbits. What is open: no temperature is derived, since $\beta$ is a parameter of the state and the algebra fixes no scale, and the construction is one qubit.

## What the Article Does Not Claim

The article keeps its own list of proven obstructions. These are the ones that change what a reader can expect.

- No scale: the algebra fixes no length, mass, coupling or dimensionless ratio; every scale is an input.
- No preferred time and no *selected* Hamiltonian element; the algebra fixes no arrow of time, and the dynamics is imported. This is a statement about what the algebra selects, not about what the corpus contains: the corpus develops Hamiltonians on five carriers (element, operator, modular logarithm, function, density).
- No single norm is both multiplicative and positive: the Euclidean norm is positive but not multiplicative, the biquaternion norm multiplies but is indefinite.
- The state module is canonical (the unique simple module $S\cong\mathbb{C}^2$); only its *split* into two amplitudes depends on a chosen idempotent. No commutation relation in the algebra: the canonical commutator must be imported. No complex structure in the sector. Multiplication is blind to the value.
- The *intrinsic* internal group of $\mathbb{B}$ stops at $\mathrm{U}(2)$; $SU(3)$ cannot be read off $\mathbb{B}$ itself, since its modules have even complex dimension and no triplet is a $\mathbb{B}$-module. It is present in the enlarged carrier $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$, where $\mathrm{U}(4)\supset\mathrm{SU}(4)\supset\mathrm{SU}(3)$ acts on $\mathbb{C}^3\subset\mathbb{C}^4$. There is no three-level system in the *element* carrier: the nilpotency index is two, so at most two orthogonal idempotents sum to $e_t$; a three-level Hamiltonian exists as an operator in $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$.
- The algebra is single-qubit. Composition is by tensor powers of the state module, $S^{\otimes n}$ with joint algebra $M_{2^{n}}(\mathbb{C})$, and no $n\ge2$ returns a biquaternion algebra; composition costs the per-subsystem label.
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

- It is not a measurement prediction at an accessible scale. The new mathematics is proved from the definitions and no experiment bears on it. The new physics is proposed, resting on the identification of the two sectors. The Primordial Model is falsifiable — six leptoquarks, a mass ratio and a tree-level $K_L\to\mu e$ are named predictions — but every departure sits at or above the strong-breaking scale, which enters as a lower bound and never as an upper one: nine generators stay massless, six acquire the scale, and the sextet is pushed past $8.169\times10^{-15}$ ($8.169\times10^{-15}$) by the kaon channel.
- The framework is currently empirically equivalent to standard physics, and it makes no prediction that distinguishes it; that is not an absence of content, since what is new is mathematics, which needs no experiment, and interpretations that reorganise known results.

## Object and Reading

The distinction is the spine of the review. The biquaternion norm is the object's number: it multiplies, and it is the interval $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ on $\mathbb{B}_{\Phi}$ and the information $\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$ on $\mathbb{B}_{\Psi}$. The doubled scalar part is the reading: a boost moves it, so energy is frame-dependent ($E=m\cosh\theta_{\mathrm{rap}}$) and the read impurity moves with it ($N'=N/t^{2}$, with $t$ the image scalar part), while the mass and $N$ stay fixed. The two cases differ only because the quantum object is normalised by a form that does not multiply.

## Numbers Kept From the Original

| Quantity | Value in the original |
|---|---|
| Algebra | $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$, eight real dimensions, associative, not a division algebra |
| Sectors | two four-real-dimensional fixed spaces, $\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}$; $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$ |
| Inertias | material norm $(3,1)$; Hermitian form $(4,0)$ on the whole algebra; plain form $(4,0)$ on $\mathbb{B}_{\Psi}$ and $(0,4)$ on $\mathbb{B}_{\Phi}$ |
| Light cone | $\langle\tilde Q\rangle_{\natural}=0$; witness $3ie_t+\vec e_x+2\vec e_y+2\vec e_z$ with $-9+1+4+4=0$ |
| Lorentz group | $SL(2,\mathbb{C})$ of unit norm, dimension six, $G/\{\pm e_t\}\cong SO_{+}(1,3)$ |
| Conservation | $E=-i\,\mathrm{Sc}\,\tilde P_{\Phi}$; $\langle\tilde P_{\Phi}\rangle_{\natural}=-E^{2}+p^{2}=-m^{2}$; $E=m\cosh\theta_{\mathrm{rap}}$; $E=m+T$ |
| Information | $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tfrac14(1-\lvert\vec s_{\Psi}\rvert^{2})$; $S=h\bigl(\tfrac{1+\sqrt{1-4\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}}{2}\bigr)$ |
| States | pure $\tilde Q_{\mathrm{id}}=\tfrac12(e_t\pm i\vec u)$, norm $0$; mixed $\tfrac12(e_t+i\vec s_{\Psi})$ with $\lvert\vec s_{\Psi}\rvert\le1$; $\det\mathsf{M}_2=(1-\lvert\vec s_{\Psi}\rvert^{2})/4\ge0$; $\mathrm{Sc}=\tfrac12$ |
| Boost | scalar part of image $\tfrac12(\cosh\theta_{\mathrm{rap}}+s_{\Psi\parallel}\sinh\theta_{\mathrm{rap}})$; $N'=N/(\cosh\theta_{\mathrm{rap}}+s_{\Psi\parallel}\sinh\theta_{\mathrm{rap}})^{2}$; radius $\tanh\theta_{\mathrm{rap}}$ from the maximally mixed state |
| Thermal | radius $\tanh\Theta$; impurity $\tfrac14\operatorname{sech}^{2}\Theta$; Curie $\lvert\vec s_{\Psi}\rvert\simeq\Theta$ with error $\Theta^{2}/3$; $\chi/\beta=4N$; saturation $1-\lvert\vec s_{\Psi}\rvert=2e^{-2\Theta}/(1+e^{-2\Theta})$; $\Theta\mapsto\Theta-\theta_{\mathrm{rap}}$ |
| Primordial Model | fifteen anti-Hermitian derivations, split $15=9+6$, of a sixteen-dimensional Hermitian part of rank three; breaking spectrum $0^{9}\oplus(-4i)^{3}\oplus(+4i)^{3}$; nine massless, six acquire the scale; sextet past $8.169\times10^{-15}$ ($8.169\times10^{-15}$) |
| Corpus | 400+ physics articles beside 300+ in the biquaternion chapter of the mathematics corpus; that chapter holds 302, of which 216 sit in the twelve biquaternion structures |

## Five-Sentence Summary

1. The biquaternion algebra contains Material Physics, Relativity and quantum physics as a matter of algebra, in two complementary four-real-dimensional subspaces joined by multiplication by $i$.
2. The material sector carries the four-vectors and the interval, and the forces of Material Physics are built on them, because its quaternion norm is multiplicative, real of inertia $(3,1)$, and its unit elements are $SL(2,\mathbb{C})$, the double cover of the Lorentz group, acting by $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$, with the light cone as the norm's zero set; the same group acts on $\mathbb{B}_{\Psi}$, where only the rotation part is a channel and a boost is a frame change.
3. The informational sector carries the state and Born weight because the Hermitian elements, and only they, have real spectra and a positive cone, so the observables and the states are elements of that sector, the pure states its idempotents, the mixed states its positive normalised cone, and the Born weight its normalised Hermitian form.
4. One operation $\Gamma$ serves as Lorentz transformation, evolution and measurement under three normalisations, and it fixes two numbers, the doubled scalar part and the biquaternion norm — four conservation laws, with energy moved by a boost and mass fixed, and normalisation fixed while the information moves.
5. A boost preserves the cone and the norm and moves the state off the slice, so the read purity and Bloch radius are frame-dependent while the invariant is not, and the thermal structure follows from the same geometry without a Wick rotation; but the framework fixes no scale, carries one qubit, and is currently empirically equivalent to standard physics.

## One-Sentence Version

The biquaternion algebra already contains both special relativity and quantum physics — the material sector supplying the four-vectors and the interval from its multiplicative norm, the informational sector supplying the observables, states and Born weight from its Hermitian form, and the Lorentz group acting on both sectors — and the two are joined by multiplication by the imaginary unit, one operation and one identity giving the conservation laws, with the object's invariant separated from the observer's reading.

## What This Simplification Omits

- The derivation of the four forms and the four algebraic norms, the matrix-trace reading, and the Krein form.
- The interlock of the commutator and anticommutator, and the detailed algebraic steps of the Lorentz action.
- The Wigner-rotation treatment of entanglement with spread momentum, and the boundary of the single-qubit statement.
- The catalogues of established results in physics (Maxwell's four equations collapsing to $\tilde\nabla_\Phi\tilde F=-Z\tilde J_{\Phi}$, the Klein–Gordon–Dirac factorisation, the optional reading of the polar word as a probability fluid and pilot wave) and in mathematics (the sesqualgebras, the twelve biquaternion structures, the Bochner theorem for the biquaternion transform), with their article counts.
- The Primordial Model and vacuum-restructuring details beyond the counts and the scale bound, the Excitation Ladder Theory of Flavour, and the multi-qubit extension's three-qubit measures and parity rule.
- The examination and refusal of three claimed dimensionless relations (the algebrodynamical charge, Barut's quartic lepton formula, the Bhabha–Gel'fand–Yaglom spin–mass formula), and the twelve common misreadings.
- The full Summary of Notation table and the article's own Summary.

The numbers from those sections that bear on the retained argument are kept in the table above. What the reader does not get is the proofs, the catalogues, the particle model's construction and the misreading list.
