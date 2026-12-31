# __The Relativistic Quantum Space as a Fluid (simplified)__

----> <a href="../articles_physics/the-relativistic-quantum-space-as-a-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The object of the corpus's relativistic quantum theory is one element $\tilde{\Xi}\in\mathbb{B}$ at each event, and its polar word $\tilde{\Xi}=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm r}$ — a scale, an angle, a boost and a rotor, four algebraically distinct factors consuming all eight real data with $1+1+3+3=8$ — reads that element as a fluid's density, action, four-velocity and spin direction: the fluid is not a model laid over the theory but the algebra's own factorisation of one element, exact on the N-Regular elements and undefined on the zero-divisor cone.

## The Load-Bearing Ideas

### 1. The object, and why "relativistic" and "quantum" are properties of the algebra

$$
\tilde{\Xi}=\Xi_t e_t+\Xi_x\vec e_x+\Xi_y\vec e_y+\Xi_z\vec e_z,
$$

with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$: four complex coefficients, eight real numbers. The two equations of the reading are the algebra's own operators acting on it: the scalar case the biquaternionic Klein–Gordon equation $(\Box_{\Phi}-4\pi^{2}\nu_{m}^{2})\tilde{\Xi}=0$ with $\nu_{m}=m$ (and $\Box_{\Phi}$ central with real coefficients, so the one biquaternion equation is four complex equations, one per coefficient); the spinor case the biquaternionic Dirac equation, one element acting on another by left multiplication,

$$
\tilde{\nabla}_{\Phi}\tilde{\Xi}_{R}=2\pi\nu_{m}\tilde{\Xi}_{L},\qquad(\tilde{\nabla}_{\Phi})^{\natural}\tilde{\Xi}_{L}=2\pi\nu_{m}\tilde{\Xi}_{R}.
$$

"Relativistic" is a property of the algebra and not an add-on: a Lorentz transformation is an invertible multiplication $\tilde{\Xi}\mapsto\tilde{M}\tilde{\Xi}$ with $N(\tilde{M})=1$ (the quaternionic norm unchanged), and $N$ is central so it is carried into itself; the d'Alembertian is central too, so the covariance *is* the multiplication. "Quantum" here is quantum-mechanical and not quantized: $\frac{1}{2\pi}$ enters twice — through $\nu_{m}=m$ and through the phase, which carries the action in units of $\frac{1}{2\pi}$ — and there is one field, no Fock space, no creation operator, no vacuum, no trace.

### 2. Why a fluid is the right word: the count, and the four types

The objection must come first: any complex field can be written as modulus times phase and the modulus called a density, and a rewriting that decorates an equation with fluid words has explained nothing. The answer is the count, and the count is exact. The element has eight real data; the word has a scale (one number), an angle (one), a boost (a rapidity and a unit axis, three) and a rotor (an angle and a unit axis, three), and $1+1+3+3=8$ uses every datum and leaves no parameter free. A re-description whose parameters can vary is a model of the field; one whose parameters cannot vary is the field in other coordinates — the word is the second kind.

The factors are of four different types, which is why the reading is a fluid and not a relabelling: the scale is real and central, the phase central imaginary, the boost Hermitian positive, the rotor a real unit quaternion. The word is

$$
\tilde U_{\Psi,\mathrm{b}}=\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{b}},\qquad
\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r},
$$

with $\varrho>0$, $-\tfrac{\pi}{2}<\theta_{\mathrm{pha}}\le\tfrac{\pi}{2}$, $\theta_{\mathrm{rap}}\ge0$ and $\theta_{\mathrm{rot}}\in[0,2\pi]$.

| factor | type | range | fluid variable | read from |
|---|---|---|---|---|
| $\varrho$ | real, positive | $\varrho>0$ | density, $\rho_{\mathrm{num}}=\varrho^{2}$ | the scale |
| $e^{i\theta_{\mathrm{pha}}}$ | central imaginary | $-\tfrac{\pi}{2}<\theta_{\mathrm{pha}}\le\tfrac{\pi}{2}$ | action, $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$ | the phase |
| $\tilde U_{\Psi,\mathrm{b}}$ | Hermitian positive | $\theta_{\mathrm{rap}}\ge0$, unit axis $\vec u_{\mathrm{b}}$ | four-velocity, $\tilde V_{\Phi}=ic\tilde U_{\Psi,\mathrm{b}}^{-2}$ | the boost |
| $\tilde u_{\mathrm r}$ | real unit | $\theta_{\mathrm{rot}}\in[0,2\pi]$, unit axis $\vec u_{\mathrm r}$ | spin direction, $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ | the rotor |

The velocity and the spin are the two non-central factors, each read by its own bilinear; the boost is the Hermitian factor and the rotor the real-unitary one, so the algebra separates what a fluid separates — motion and internal rotation:

| bilinear | value | reads | does not read |
|---|---|---|---|
| $\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi}$ | $i\,\gamma\rho_{\mathrm{num}}e_t+\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rap}}$, $\vec u_{\mathrm{b}}$ (spinor case) | $\theta_{\mathrm{pha}}$, $\theta_{\mathrm{rot}}$, $\vec u_{\mathrm r}$ |
| $\tilde S_{\Psi}=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec s$ | a Hermitian element along $\vec s$ | $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rot}}$, $\vec u_{\mathrm r}$ | $\theta_{\mathrm{pha}}$, $\theta_{\mathrm{rap}}$, $\vec u_{\mathrm{b}}$ |
| $\langle\tilde{\Xi}\rangle_{\natural}$ | $\rho_{\mathrm{num}}e^{2i\theta_{\mathrm{pha}}}$ | $\rho_{\mathrm{num}}$, $2\theta_{\mathrm{pha}}$ | the two frames |

The third row is where the angle lives: it enters no current and no spin, which is the precise sense in which the field carries an angle that no bilinear of the algebra sees, and why the phase can be moved between the factors without consequence. The velocity row is the spinor row; the scalar case reads its velocity from the phase — a central field has $\tilde U_{\Psi,\mathrm{b}}=e_t$, so $\tilde V_{\Phi}=ic\tilde U_{\Psi,\mathrm{b}}^{-2}$ returns $i\,e_t$, the velocity of a field at rest whatever its momentum, whereas the scalar fluid's velocity is the phase gradient $\tilde V_{\Phi}=\tilde P_{\Phi}/m$ with $\tilde P_{\Phi}=\tilde{\nabla}_{\Phi}S$, the two agreeing in form $\gamma(i\,e_t+\vec v)$ because the momentum carries in its temporal component the $\gamma$ the collapsed boost cannot supply. The factor of two in the angle is not decoration: the field carries $e^{i\theta_{\mathrm{pha}}}$ and the norm $e^{2i\theta_{\mathrm{pha}}}$, so every bilinear built from the norm runs at twice the field's rate — for a superposition of two branches the density beats at the difference of their rates and the norm's argument runs at their sum, and the density is insensitive to the sign of the angle.

### 3. The domain: Invertibility, and the cone

The word is a parametrisation of the invertibles, so it exists exactly on them. The quaternionic norm is the determinant of the $2\times2$ image, and the invertibles are the elements of nonzero norm:

$$
\text{the complete polar decomposition of }\tilde{\Xi}\text{ exists}\iff N(\tilde{\Xi})\neq0\iff\tilde{\Xi}\text{ is }N\text{-regular}.
$$

The complement is the zero-divisor cone, a complex hypersurface — two real conditions, real codimension two, measure zero — and there is no third case and no extension to $N=0$. The domain is a condition at each event, not an invariant of the flow: $N(\tilde{\Xi})\neq0$ is asked at an event and is not conserved. The Klein–Gordon equation is second order, so a field that vanishes with a non-zero time derivative is off the nodal set at once — with $\Xi_t(0,x)=0$, $\partial_{t'}\Xi_t(0,x)$ an invertible element packet of width $2$ and $2\pi\nu_{m}=1$, the maximum modulus is $0.050$ at $t=0.05$ and $0.198$ at $t=0.2$. The Dirac field leaves the cone too, because the mass couples the two chiral pieces and a field carrying one piece alone does not keep one alone: the determinant's modulus rises from zero to $0.196$ at $t=0.2$ and $0.369$ at $t=0.4$. Only the Schrödinger flow, left multiplication by an invertible element, has a multiplicative norm and a preserved cone — so the word is a chart on the field at an event, and the field can leave the chart's domain without leaving the equation.

In the scalar case the cone is the nodal set: on the centre $\langle\tilde{\Xi}\rangle_{\natural}=\Xi_t^{2}$, so $N=0$ iff $\Xi_t=0$, and what fails at the node is the differentiability of the action, not the density, which vanishes with it. In the spinor case the cone is strictly larger than the nodal set: two families lie on it with a density that is nowhere zero — a part of definite value, $\tilde X\vec e_z=\pm i\tilde X$, is a zero divisor at every amplitude because $\tilde X(\vec e_z\mp ie_t)=0$ with a nonzero bracket; and a one-sided plane wave, $\tilde\Upsilon_{\Phi}\tilde\Xi_{0}=0$ with $\tilde\Upsilon_{\Phi}$ null, has $N(\tilde\Xi_{0})=0$ everywhere, since a null $\tilde\Upsilon_{\Phi}$ is itself a non-zero zero divisor that annihilates $\tilde\Xi_{0}$. What survives on the cone is the two-factor decomposition $\tilde{\Xi}=\tilde\Xi_{H}\tilde\Xi_{0}$ with $\tilde\Xi_{H}$ Hermitian positive semidefinite and $\tilde\Xi_{0}$ a partial isometry, defined on the whole algebra; the four-factor word is the finer decomposition, and it is the one a fluid needs because only it separates velocity from spin. The restriction is not an approximation: nothing is expanded in a small parameter and nothing is dropped at a boundary — a field that reaches the cone has no fluid description at the event where it reaches it.

### 4. The two cases

|  | scalar case | spinor case |
|---|---|---|
| element | central, $\tilde{\Xi}=\Xi_t e_t$ | general, four coefficients |
| word | $\varrho\,e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ | four factors |
| data at an event | $\rho_{\mathrm{num}}$, $S$, $\varepsilon=\pm1$ | $\rho_{\mathrm{num}}$, $S$, $\theta_{\mathrm{rap}}$, $\vec u_{\mathrm{b}}$, $\theta_{\mathrm{rot}}$, $\vec u_{\mathrm r}$ |
| equations | two real equations from one complex one | four coupled brackets |
| closure | closed: continuity and energy | not closed: the brackets are constrained and not determined |
| vorticity | the four-velocity is a gradient | not a gradient: the frame's curl is the source |
| domain | the cone is the nodal set | the cone is strictly larger than the nodal set |

The scalar case closes because the boost has nothing to carry: with a central field the boost is $e_t$ and the rotor is $\varepsilon e_t$, so two of the four factors collapse to the identity and a sign. A central element has $B^{2}=0$, so it lies in the scaled unipotent stratum $\Sigma_{10}$, and there $\varepsilon=\pm1$ exactly; off that sector the sign of the scalar part is not a sign. One complex equation separates into two real ones — the relativistic Madelung–Takabayasi system, a continuity equation and an energy equation. The spinor case does not close, and the failure is structural: the derivative of the word separates into four brackets — scale, phase, boost connection, rotor connection — of four different algebraic types, the equation constrains them, and no rule of the algebra fixes one from another because the types are distinct. That non-closure is the underdetermination of the spin-half-fluid formulation.

### 5. What the presentation is not

Not second quantization. One element is not a field operator: no Fock space, no creation or annihilation operator, no vacuum, no Wick theorem, no $S$-matrix; the reading is first-quantized throughout, the quantized field being the subject of another section, and the polar decomposition of the field *operator* is not made here.

Not thermodynamics. A density and a velocity are not a thermal state: no temperature, no entropy, no partition function, no equation of state at a point. A fluid needs a state as well as a kinematics, and that state is put on the same field elsewhere. The reading and the thermal block meet at exactly one object — the scalar field's stress tensor, which is both an article of this reading and the object the thermal equation of state is built on — and the meeting is not a dependency.

Not a superfluid. The words agree and the objects do not: in condensed matter a quantum fluid is a many-body state with a macroscopic wave function, an order parameter and a spectrum of excitations, whereas here there is one element and the "wave function" is the field itself. The vocabulary is used because the algebra supplies those variables, not because a condensate is present. The one place the vocabulary pays is the nodal set, where the quantisation of circulation around a nodal line is a theorem about this field and the same theorem a superfluid's circulation obeys — an agreement of formulas with the physical difference named.

## What the Article Does Not Claim

- It does not claim the reading is an approximation: it is exact where it exists, and its domain is the invertibles.
- It does not claim the fluid is the fundamental object and the field derived from it: the order is the reverse — the element is given and the fluid read from it.
- It does not claim every solution has a fluid description: the cone is the exception, and it is populated.
- It does not claim the fluid deserves the name as a matter of algebra alone: that the variables *are* a fluid's is the programme's step, supported by the limits (the Madelung system non-relativistically, the same variables under other names in the tensor formulation of the spinor case).
- It does not claim to be second quantization, thermodynamics, or a superfluid.

## The Probability Fluid and the Pilot Wave

**The sentence.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach.

**The pair.** The probability fluid is the pair of a density and the current: the density may be the chart-free Euclidean size $\langle\tilde\Xi\rangle_{*}$ or the conserved magnitude $\rho_{P}=\lvert\rho_{\mathrm{chg}}\rvert$ (equal at the spinor rung, related by $\gamma$ at the scalar rungs), and the velocity is $\vec v=\vec j/\rho_{P}$ with $\partial_{t'}\rho_{P}+\vec\nabla_\Phi\cdot\vec j=0$. Continuity carries $\rho_{P}$ along the flow (equivariance); that the numbers are observed frequencies is the empirical bridge and is used by neither the pair nor the guidance.

**The pilot wave.** The beable is a flow line — the integral curve of $\vec v$ — a property of the one element at an event: no configuration space, no particle, no second object. The guidance is one-way (no back-reaction), there is no collapse, and no foliation enters, the four-velocity $\tilde V_{\Phi}=\tilde J_{\Phi}/\rho_{\mathrm{num}}$ being built from the boost. The reading is exact off the zero-divisor cone, of measure zero; its spin direction is the rotor's, and a measurement axis is the declared-context axis.

**Two scope notes.** The conserved current is the algebra's own element: $\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi}=i(\tilde\Xi\tilde\Xi^{*})^{\natural}=i\bar{\tilde\Xi}\,\tilde\Xi^{\natural}$ on the N-regular set, the natural conjugate of the mirror bilinear (The Current Algebra); conservation is settled on the plane-wave sectors and open on the cone: the minimal-coupling article's divergence test fails on the lightlike solution it exhibits; the Hermitian current of The Current Algebra, §*The Conserved Hermitian Current of the Pair*, is conserved on the one-sided massless solution and, for the pair, the two-part current — the element $i[(\tilde\Xi_R\tilde\Xi_R^{*})^{\natural}+\tilde\Xi_L\tilde\Xi_L^{*}]$ — while $\tilde J_\Phi$ of the sum is not. The non-closure of the four brackets and the three choices of transport belong to the spin-half fluid.

**Not particle Bohmian mechanics.** No particle beable, no wave functional over field configurations: nothing is added to $\mathbb{B}$.

**Not the Bohm–Hiley field form either.** The current-over-density form is shared, the arena is not: the field form guides a field configuration by a functional current over a functional density on the space of configurations, while here the guidance is pointwise $u_{\imath}=j_{\imath}/\rho_{\mathrm{num}}$ at an event. The corpus carries no wave functional, so equality is not established.

## Five-Sentence Summary

1. The field is one element with eight real data, and its two equations are the algebra's own operators acting on it, relativistic covariance being the central multiplication.
2. The polar word's four factors are of four algebraically distinct types and consume all eight data as $1+1+3+3=8$, so the fluid variables are a re-coordinatisation and not a model.
3. The current reads scale and boost (or scale and phase, in the scalar case), the spin reads scale and rotor, and the phase is read only by the argument of the norm, at twice the field's rate.
4. The word exists exactly on the N-Regular elements, the cone being the nodal set in the scalar case and strictly larger in the spinor case, and the field can leave the chart without leaving the equation.
5. The scalar case closes into continuity and energy while the spinor case does not, and the reading is neither second quantization, nor thermodynamics, nor a superfluid.

## One-Sentence Version

In biquaternion form the relativistic quantum field is one element per event whose polar decomposition into scale, angle, boost and rotor is a fluid's density, action, velocity and spin — an exact re-coordinatisation on the invertibles, a chart with a domain, and nothing more.

## What This Simplification Omits

- The introduction's survey of the thirty-six-article fluid family and the roadmap, the derivation of the word (cited to its own articles), the discussion of the cone's geometry and its own article, and the summary, notation and further reading.

Kept: the element and its basis; both equations with the centrality remarks; the "relativistic"/"quantum" readings; the count $1+1+3+3=8$ with the model-versus-coordinates distinction; the four factor types with ranges and the two tables; the scalar velocity remark and the factor-of-two argument; the Invertibility box and the cone's two real conditions; the two numerical excursions with all quoted values; the scalar and spinor cone descriptions; the two-factor decomposition; the scalar/spinor table with closure and vorticity; the three denials; and the established/interpretation/not-claimed split.
