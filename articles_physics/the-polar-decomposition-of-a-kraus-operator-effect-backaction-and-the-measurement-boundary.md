# __The Polar Decomposition of a Kraus Operator: Effect, Backaction and the Measurement Boundary__

----> <a href="../articles_physics_simplified/the-polar-decomposition-of-a-kraus-operator-effect-backaction-and-the-measurement-boundary_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## Introduction

A Kraus operator is the amplitude of one outcome, not the outcome itself. The probability of the outcome is the trace of the effect $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}$; the post-measurement state is the normalized image $\tilde M_{\mathrm{kraus}}\tilde{Ϛ}_{\Psi}\tilde M_{\mathrm{kraus}}^{*}$; and the element $\tilde M_{\mathrm{kraus}}$ carries both, together with a phase that the probability discards. This article asks what the polar decomposition of $\tilde M_{\mathrm{kraus}}$ says about the three objects.

The thesis is one sentence. **Every Kraus operator factors as $\tilde M_{\mathrm{kraus}}=\tilde M_{\mathrm{kraus},H}\tilde M_{\mathrm{kraus},0}$, with $\tilde M_{\mathrm{kraus},H}$ Hermitian positive semidefinite and $\tilde M_{\mathrm{kraus},0}$ a partial isometry; the positive factor is the outcome's strength, the partial isometry is its backaction, and the effect is the squared strength conjugated by the backaction, $\tilde{\mathcal E}_{\Psi}=\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}=\tilde M_{\mathrm{kraus},0}^{*}\tilde M_{\mathrm{kraus},H}^{2}\tilde M_{\mathrm{kraus},0}$.** Three consequences follow. A one-Kraus channel is trace preserving exactly when the strength is trivial, $\tilde M_{\mathrm{kraus},H}=e_t$, and then the channel is $*$-unitary. A sharp outcome has a rank-one amplitude on the N-null cone, where the strength is a scaled projection and the backaction a partial isometry. And the reversibility of a channel is its Kraus rank, not the strength of any single term: a channel can be a sum of terms whose individual polar factors are $*$-unitary and still be irreversible.

The distinction between one Kraus operator, an instrument, and a channel is the source of most misreadings: the polar decomposition is always available for one operator, while the one-Kraus unitarity and the multi-Kraus irreversibility are statements about a channel.

This article is the pilot of the polar programme in the physics corpus: the object is the Kraus operator of a measurement outcome, the examples are two-dimensional, and every numerical claim is checked in the matrix model. It does not derive the measurement postulate or classify channels; it tests the grammar of the generalized Cartan pairing on the object where that grammar has the most work to do.

The conventions are those of the companion articles. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^{2}=-e_t$, and central scalar imaginary $i$. The Hermitian conjugation is ${}^{*}$, the Hermitian subspace is $\mathbb{B}_{\Psi}$, the anti-Hermitian subspace is $\mathbb{B}_{\Phi}$. A state is $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$ with $\vec s_{\Psi}\in\mathbb{R}^{3}$ and $|\vec s_{\Psi}|\leq1$. The positive factor of the polar decomposition is written $\tilde M_{\mathrm{kraus},H}$ and the partial isometry $\tilde M_{\mathrm{kraus},0}$; they are the $\tilde M_{\mathrm{kraus},H}$ and $\tilde M_{\mathrm{kraus},0}$ of the generalized Cartan pairing, and the subscripts keep them apart from the Hamiltonian $\tilde{H}_{\Psi,\mathrm{ham},R}$ and the $*$-unitary element $\tilde M_{\mathrm{kraus},0}$ of a channel. The doubled scalar part is $2\,\mathrm{S}\tilde Q=2\operatorname{S}\tilde Q=2Q_t$, read at normalisation.

The projections are idempotents, and in the potency vocabulary a non-trivial one is an element of the scaled idempotent stratum $\Sigma_{01}$ with coefficient $\alpha=1$; a scaled effect $\lambda\tilde Q_{\mathrm{id}}$ with $\lambda\neq1$ is the same idempotent with $\alpha=1/(2Q_t)=\lambda$, that is, at potency $\alpha^{-1}=1/\lambda$.

## The Results It Uses

| result | established in | used here for |
|---|---|---|
| the generalized Cartan pairing on all of $\mathbb{B}$ | [The Polar Decomposition of a Biquaternion](../articles_maths/the-polar-decomposition-of-a-biquaternion.html), §*The Isometry Factor* | $\tilde M_{\mathrm{kraus}}=\tilde M_{\mathrm{kraus},H}\tilde M_{\mathrm{kraus},0}$, $\tilde M_{\mathrm{kraus},H}=\sqrt{\tilde M_{\mathrm{kraus}}\tilde M_{\mathrm{kraus}}^{*}}$, $\tilde M_{\mathrm{kraus},0}=\tilde M_{\mathrm{kraus},+,H}\tilde M_{\mathrm{kraus}}$ |
| the Cartan pairing off the null cone | **The Cartan Hermitian Pairing of the Polar Decomposition of Biquaternions**, §*The Statement* | the invertible case, where $\tilde M_{\mathrm{kraus},0}$ is $*$-unitary |
| the rank-one Hermitian idempotents | [The Two Idempotents of a Root of One](../articles_maths/the-two-idempotents-of-a-root-of-one.html), §*The Classification of the Idempotents* | the sharp outcome $\tilde M_{\mathrm{kraus}}=\tilde Q_{\mathrm{id}}$ and the Bloch form of its projections |
| the zero-divisor cone | [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html), §*The Zero Divisor Set* | the boundary where the amplitude loses rank |
| the Kraus representation and the channel dichotomy | [*Quantum Channels and the Reversible/Irreversible Dichotomy*](quantum-channels-and-the-reversible-irreversible-dichotomy.html), §*The Kraus Representation* | the instrument and channel context |
| the effect as a Kraus square | [*POVMs and the Positive Cone in Biquaternionic Form*](povms-and-the-positive-cone-in-biquaternionic-form.html), §*The post-measurement state* | $\tilde{\mathcal E}_{\Psi}=\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}$ and the Born weight |

## The Object and the Three Levels

### One Operator, One Outcome, One Channel

An **instrument** is a family of completely positive maps indexed by an outcome. In the algebra it is a family of Kraus operators $\tilde M_{\mathrm{kraus},y}$ with

$$
\tilde{\mathcal E}_{\Psi,y}=\tilde M_{\mathrm{kraus},y}^{*}\tilde M_{\mathrm{kraus},y},\qquad \sum_y\tilde{\mathcal E}_{\Psi,y}=e_t,\qquad p_y=2\,\mathrm{S}\!\left(\tilde{Ϛ}_{\Psi}\,\tilde{\mathcal E}_{\Psi,y}\right),\qquad \tilde{Ϛ}_{\Psi,y}=\frac{\tilde M_{\mathrm{kraus},y}\tilde{Ϛ}_{\Psi}\tilde M_{\mathrm{kraus},y}^{*}}{p_y}.
$$

Dropping the outcome label gives the **channel**

$$
Ξ(\tilde{Ϛ}_{\Psi})=\sum_y\tilde M_{\mathrm{kraus},y}\tilde{Ϛ}_{\Psi}\tilde M_{\mathrm{kraus},y}^{*}.
$$

A single Kraus operator is a channel only when it is the whole instrument, that is, when $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}=e_t$. Otherwise it is one outcome among several, and its effect is not the identity.

The polar decomposition is a statement about $\tilde M_{\mathrm{kraus}}$, not about the channel. It exists for every $\tilde M_{\mathrm{kraus}}\in\mathbb{B}$, including $\tilde M_{\mathrm{kraus}}=0$. It is unique once the initial and final projections are fixed, and it does not require the trace-preservation condition. The channel statements enter only when the Kraus operators are summed or when the one-term condition is imposed.

### The Three Statements That Must Not Be Confused

| statement | object | condition | content |
|---|---|---|---|
| polar form | one Kraus operator | none | $\tilde M_{\mathrm{kraus}}=\tilde M_{\mathrm{kraus},H}\tilde M_{\mathrm{kraus},0}$ |
| one-Kraus channel | the map $\tilde{Ϛ}_{\Psi}\mapsto\tilde M_{\mathrm{kraus}}\tilde{Ϛ}_{\Psi}\tilde M_{\mathrm{kraus}}^{*}$ | $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}=e_t$ | $\tilde M_{\mathrm{kraus}}$ is $*$-unitary, $\tilde M_{\mathrm{kraus},H}=e_t$ |
| irreversible channel | the sum $\sum_y\tilde M_{\mathrm{kraus},y}\cdot\tilde M_{\mathrm{kraus},y}^{*}$ | minimal Kraus rank $\geq2$ | no single $*$-unitary represents the map |

The three rows are independent. A single Kraus operator can have a non-trivial $\tilde M_{\mathrm{kraus},H}$ and still be a legitimate outcome of an instrument. A single Kraus operator can have a trivial $\tilde M_{\mathrm{kraus},H}$ and belong to an irreversible channel. A channel can be a sum of two terms whose individual $\tilde M_{\mathrm{kraus},H}$ are scalar and whose individual $\tilde M_{\mathrm{kraus},0}$ are $*$-unitary, and still be irreversible.

## The Polar Form of a Kraus Operator

### The Factorization

The generalized Cartan pairing, read with $\tilde Q=\tilde M_{\mathrm{kraus}}$, gives the following. For every $\tilde M_{\mathrm{kraus}}\in\mathbb{B}$ there is exactly one pair $(\tilde M_{\mathrm{kraus},H},\tilde M_{\mathrm{kraus},0})$ with

1. $\tilde M_{\mathrm{kraus},H}$ Hermitian positive semidefinite and $\operatorname{ran}\tilde M_{\mathrm{kraus},H}=\operatorname{ran}\tilde M_{\mathrm{kraus}}$;
2. $\tilde M_{\mathrm{kraus},0}$ a partial isometry, $\tilde M_{\mathrm{kraus},0}\tilde M_{\mathrm{kraus},0}^{*}\tilde M_{\mathrm{kraus},0}=\tilde M_{\mathrm{kraus},0}$, with $\tilde M_{\mathrm{kraus},0}^{*}\tilde M_{\mathrm{kraus},0}$ the projection onto $\operatorname{ran}\tilde M_{\mathrm{kraus}}^{*}$ and $\tilde M_{\mathrm{kraus},0}\tilde M_{\mathrm{kraus},0}^{*}$ the projection onto $\operatorname{ran}\tilde M_{\mathrm{kraus}}$;
3. $\tilde M_{\mathrm{kraus}}=\tilde M_{\mathrm{kraus},H}\tilde M_{\mathrm{kraus},0}$.

It is

$$
\boxed{\;\tilde M_{\mathrm{kraus},H}=\sqrt{\tilde M_{\mathrm{kraus}}\tilde M_{\mathrm{kraus}}^{*}},\qquad \tilde M_{\mathrm{kraus},0}=\tilde M_{\mathrm{kraus},+,H}\tilde M_{\mathrm{kraus}}\;},
$$

with $\tilde M_{\mathrm{kraus},+,H}$ the Moore–Penrose inverse. This is the generalized polar decomposition of the mathematical article; it is cited, not re-proved.

### Strength and Backaction

In the singular value form, with at most two terms because $\mathbb{B}\cong M_2(\mathbb{C})$,

$$
\tilde M_{\mathrm{kraus}}=\sum_{\imath}\sigma_i\,u_i v_i^{*},\qquad \tilde M_{\mathrm{kraus},H}=\sum_{\imath}\sigma_i\,u_i u_i^{*},\qquad \tilde M_{\mathrm{kraus},0}=\sum_i u_i v_i^{*},
$$

with $\sigma_i\geq0$, and $u_i,v_i$ orthonormal in the matrix model. The two readings are:

- **strength**: the unordered pair $\{\sigma_1,\sigma_2\}$, the eigenvalues of $\tilde M_{\mathrm{kraus},H}$. It is basis-independent; it is the list of singular values of $\tilde M_{\mathrm{kraus}}$.
- **backaction**: the partial isometry $\tilde M_{\mathrm{kraus},0}$, which carries the input direction $v_i$ to the output direction $u_i$. Off the cone it is $*$-unitary; on the cone it has rank one.

The strength is what the outcome probability can see: the effect has eigenvalues $\sigma_i^{2}$. The backaction is what the probability discards: two amplitudes with the same singular values but different $\tilde M_{\mathrm{kraus},0}$ have the same effect and different post-measurement states.

The domains are fixed once and for all:

| statement | domain | factors |
|---|---|---|
| generalized polar form | every $\tilde M_{\mathrm{kraus}}\in\mathbb{B}$, including $0$ | $\tilde M_{\mathrm{kraus},H}\geq0$, $\tilde M_{\mathrm{kraus},0}$ a partial isometry |
| Cartan pairing off the cone | $\langle\tilde M_{\mathrm{kraus}}\rangle_{\natural}\neq0$ | $\tilde M_{\mathrm{kraus},H}>0$, $\tilde M_{\mathrm{kraus},0}$ $*$-unitary |
| one-Kraus channel | $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}=e_t$ | $\tilde M_{\mathrm{kraus},H}=e_t$, $\tilde M_{\mathrm{kraus},0}=\tilde M_{\mathrm{kraus}}$ $*$-unitary |
| null case | $\langle\tilde M_{\mathrm{kraus}}\rangle_{\natural}=0$, $\tilde M_{\mathrm{kraus}}\neq0$ | $\operatorname{rank}\tilde M_{\mathrm{kraus},H}=1$, $\tilde M_{\mathrm{kraus},0}$ rank one |

The strength decides the case of the operator, not the case of the channel; the four cases are collected in §*The Three Strata*.

## Trace Preservation Is the Triviality of the Strength

### The One-Kraus Channel

Let $\tilde M_{\mathrm{kraus}}$ be the single Kraus operator of a channel. Trace preservation is

$$
\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}=e_t .
$$

In $\mathbb{B}\cong M_2(\mathbb{C})$ this makes $\tilde M_{\mathrm{kraus}}$ invertible, with inverse $\tilde M_{\mathrm{kraus}}^{*}$; then $\tilde M_{\mathrm{kraus}}\tilde M_{\mathrm{kraus}}^{*}=e_t$ as well. Hence

$$
\tilde M_{\mathrm{kraus},H}=\sqrt{\tilde M_{\mathrm{kraus}}\tilde M_{\mathrm{kraus}}^{*}}=e_t,\qquad \tilde M_{\mathrm{kraus},0}=\tilde M_{\mathrm{kraus}},
$$

and $\tilde M_{\mathrm{kraus}}$ is $*$-unitary. Conversely, if $\tilde M_{\mathrm{kraus},H}=e_t$ and $\tilde M_{\mathrm{kraus},0}$ is $*$-unitary, then $\tilde M_{\mathrm{kraus}}=\tilde M_{\mathrm{kraus},0}$ and $\tilde M_{\mathrm{kraus}}^{*}\tilde M_{\mathrm{kraus}}=e_t$. Therefore:

> A one-Kraus channel is trace preserving if and only if its positive factor is trivial; the channel is then conjugation by a $*$-unitary biquaternion.

This is the reversible case of *Quantum Channels and the Reversible/Irreversible Dichotomy*, read in the polar language. The Hamiltonian $\tilde{H}_{\Psi,\mathrm{ham},R}\in\mathbb{B}_{\Psi}$ generates the $*$-unitary factor through $\tilde M_{\mathrm{kraus},0}=\exp(-i\theta_{\mathrm{evo}})$, and the generator $-2\pi i\,H_{R}$ lies in $\mathbb{B}_{\Phi}$. The polar factor $\tilde M_{\mathrm{kraus},0}$ is the evolution itself; its logarithm is the material generator. The condition $\tilde M_{\mathrm{kraus},H}=e_t$ says that the evolution attenuates nothing.

The angle is $\theta_{\mathrm{evo}}$, the scalar part of $\tilde H_{\Psi,\mathrm{ham}}$ times the interval over $\frac{1}{2\pi}$: the generator is anti-Hermitian, so its scalar part is purely imaginary and the angle is real.

### What Trace Preservation Does Not Say

Trace preservation of a one-Kraus channel is not the same as trace preservation of an instrument. An instrument satisfies $\sum_y\tilde M_{\mathrm{kraus},y}^{*}\tilde M_{\mathrm{kraus},y}=e_t$; a single term need not. A term with $\tilde M_{\mathrm{kraus},H}\neq e_t$ is a legitimate outcome, and its effect is not the identity. The one-Kraus statement applies only when there is one term and no other outcome. The dephasing channel of §*Channels and Kraus Rank* is the witness: one Kraus operator is a scalar multiple of the identity, with $\tilde M_{\mathrm{kraus},0}=e_t$, and the channel is still irreversible because there is a second term.

## The Four Factors of the Amplitude

### The Word Off the Cone

Off the N-null cone the two polar factors refine into the four factors of the complete polar decomposition. With $\tilde U_{\Psi,\mathrm b}=\exp\bigl(i\tfrac{\theta_{\mathrm{rap},w}}{2}\vec u_{\mathrm b}\bigr)$ a positive Hermitian boost and $\tilde u_{\mathrm r}=\exp\bigl(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\bigr)$ a unit real quaternion,

$$
\tilde M_{\mathrm{kraus}}=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad
\tilde M_{\mathrm{kraus},H}=\varrho\tilde U_{\Psi,\mathrm b},
\qquad
\tilde M_{\mathrm{kraus},0}=e^{i\theta_{\mathrm{pha}}}\tilde u_{\mathrm r}.
$$

Here $\theta_{\mathrm{pha}}$ is the phase of the polar form: it is the argument of the central complex scalar, a real angle taken modulo a full turn, and the exponential that carries it is $\exp(i\theta_{\mathrm{pha}})$.

The grouping is the Cartan one: the scale sits with the boost and the phase with the rotor. The four factors are a change of coordinates on the invertible elements, not a further hypothesis, and they carry the eight real parameters of $\tilde M_{\mathrm{kraus}}$.

| factor | symbol | range | parameters | factor of the pair |
| --- | --- | --- | --- | --- |
| scale | $\varrho$ | $\varrho>0$ | $1$ | $\tilde M_{\mathrm{kraus},H}$ |
| phase | $e^{i\theta_{\mathrm{pha}}}$ | $\theta_{\mathrm{pha}}\in[0,2\pi)$ | $1$ | $\tilde M_{\mathrm{kraus},0}$ |
| boost | $\tilde U_{\Psi,\mathrm b}$ | $\theta_{\mathrm{rap},w}\ge0$, unit $\vec u_{\mathrm b}$ | $3$ | $\tilde M_{\mathrm{kraus},H}$ |
| rotor | $\tilde u_{\mathrm r}$ | $\theta_{\mathrm{rot}}\in[0,2\pi)$, unit $\vec u_{\mathrm r}$ | $3$ | $\tilde M_{\mathrm{kraus},0}$ |

## Further Reading

- [The Polar Decomposition of a Biquaternion](../articles_maths/the-polar-decomposition-of-a-biquaternion.html), for the theorem, its uniqueness with the initial and final projections, and the rank-one case.
- *The Cartan Hermitian Pairing of the Polar Decomposition of Biquaternions*, for the pairing off the N-null cone and the $*$-unitary factor.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the four-factor word and the action of each factor on the two sectors.
- [The Two Idempotents of a Root of One](../articles_maths/the-two-idempotents-of-a-root-of-one.html), for the rank-one idempotents and the Bloch sphere.
- [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the N-null cone and its singular locus.
- [Quantum Channels and the Reversible/Irreversible Dichotomy](quantum-channels-and-the-reversible-irreversible-dichotomy.html), for the Kraus representation, the channel dichotomy, and the dephasing channel.
- [POVMs and the Positive Cone in Biquaternionic Form](povms-and-the-positive-cone-in-biquaternionic-form.html), for effects, the effect body, and the Born rule.
- [The Measurement Problem in Algebraic Form](decoherence-as-idempotent-projection.html), for the selection problem and the $*$-unitary-versus-idempotent acting element.
- [Decoherence as Idempotent Projection](decoherence-as-idempotent-projection.html), for the dephasing channel and the pointer basis.
- [Quantum Physics in Biquaternionic Form](states-observables-and-the-born-weight.html), for the state space and the measurement update.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the trace reading of the Born weight.
- K. Kraus, *States, Effects, and Operations* (Springer, 1983), for the original formulation of completely positive maps and instruments.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the input-free operator-to-state map and the purity table that the three outcome strata follow.
- M.-D. Choi, "Completely positive linear maps on complex matrices," *Linear Algebra and its Applications* **10** (1975) 285–290, for the Choi matrix and the minimal Kraus rank.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the Kraus representation, the polar decomposition of operators, and generalized measurements.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](../articles_maths/biquaternion-measurements-povms-effects-and-the-positive-cone.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
