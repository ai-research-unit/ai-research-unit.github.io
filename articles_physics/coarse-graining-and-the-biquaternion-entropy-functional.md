# __Coarse-Graining and the Biquaternion Entropy Functional__

----> <a href="../articles_physics_simplified/coarse-graining-and-the-biquaternion-entropy-functional_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A **coarse-graining** is a description that discards fine-grained distinctions. The state of a physical system is replaced by a record of which basis operator of a partition it occupies, and the information the record carries is measured by the entropy of the induced basis operator distribution. Coarse-graining is the operation that makes entropy increase: the fine-grained descriptions of classical mechanics are conserved by the reversible flow, while the coarse-grained ones are not, and the difference between the two is the content of the second law.

This article develops the coarse-grained entropy functional of the informational sector $\mathbb{B}_{\Psi}$ of the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$. The two ingredients are both already in the framework. The **states** of the sector are the positive elements $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t + i\vec s_{\Psi})$ of $\mathbb{B}_{\Psi}$, normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ (trace one in the $2\times2$ image), the Bloch ball; its **pure states** are the idempotents, and they sit on the null cone of the biquaternion norm, which is the zero-divisor cone of the algebra. The **coarse-grainings** are the conditional expectations of the sector: the completely positive, trace-preserving, idempotent maps onto a commutative subalgebra, of which the fully dephasing channel of the companion article *Quantum Channels and the Reversible/Irreversible Dichotomy* is the canonical example. The entropy functional is the algebra's own logarithm applied to a state and paired with it through the trace:

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}\right).
$$

The article's central result is that this functional depends on the state **only through its biquaternion norm**. With $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tilde{Ϛ}_{\Psi}\tilde{Ϛ}_{\Psi}^{\natural} = \tfrac{1}{4}(1-|\vec s_{\Psi}|^2)e_t$, one has $|\vec s_{\Psi}| = \sqrt{1 - 4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}$, and therefore

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi}) = h\!\left(\sqrt{1 - 4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\right),
$$

where $h$ is the binary entropy function. The entropy vanishes exactly on the null cone, that is, exactly on the zero divisors; it is maximal at the maximally mixed state; and it measures the depth of the state inside the future cone of the biquaternion norm. The functional and the biquaternion norm are thus the same information, read as a number and as a quadratic form.

Two functionals appear below and must be kept apart, because the whole subject turns on the difference. The **spectral** value $\mathcal{S}(\tilde{Ϛ}_{\Psi})$ is a property of the state and is invariant under reversible rotor flow; it is the fine-grained reference. The **coarse-grained** value $\mathcal{S}(Ξ(\tilde{Ϛ}_{\Psi}))$ is the entropy of the image of the state under a coarse-graining $Ξ$, and it is this second number that increases under a coarse-graining. The second law, in this language, is the statement that a coarse-graining is a contraction of the Bloch ball, so that the entropy of the image is never less than the entropy of the state. The two are reconciled by the fact that the fine-grained value is the *minimum* over all preparations of the state, and hence the least coarse description the state admits.

The treatment is **classical**. The entropy here is the Shannon entropy of a coarse description, and the functional is the classical one throughout. The functional $\mathcal{S}$ coincides numerically, on the matrix representative of $\tilde{Ϛ}_{\Psi}$, with the von Neumann entropy of that $2\times 2$ density matrix, and the reader should not be misled by the coincidence: the von Neumann entropy as such, and the entropies attached to POVMs and to entanglement, belong to the informational category *Biquaternion Universe Quantum Physics*, where the companion article *Von Neumann Entropy and the Biquaternion Norm* develops them, and they are not developed here. Where the quantum interpretation is used, it is used as a bound, and it is identified as such.

The probabilities the functional is built from are themselves readings of the Hermitian form, normalised by the scalar part of the state. The weights $\eta_{\pm}$ of the spectral decomposition are $\eta_{\pm}=\langle\tfrac12(e_t\pm i\vec u_s),\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}\bigl(\tfrac12(e_t\pm i\vec u_s)\tilde{Ϛ}_{\Psi}^{*}\bigr)/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, the angle brackets being the Hermitian form and the two entries the projectors onto the two values, the star being inert on $\mathbb{B}_{\Psi}$ and the scalar part of that product real and non-negative, and the companion article *The Born Rule from the Hermitian Form — Derivation and Comparison* derives the form of that pairing and fixes the objects it relates; this article takes the form as given and uses it only to read the state's own two-outcome distribution.

The conventions are those of the companion articles. The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; the quaternion basis is $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$; the scalar imaginary is $i$, central in $\mathbb{B}$; the two four-dimensional real subspaces are the anti-Hermitian material sector $\mathbb{B}_{\Phi}$ and the Hermitian informational sector $\mathbb{B}_{\Psi}$, with $\mathbb{B} = \mathbb{B}_{\Psi} \oplus \mathbb{B}_{\Phi}$; the reduced value of an element is its doubled scalar part $2\,\mathrm{Sc}(\tilde{Q})$, with $2\,\mathrm{Sc}(e_t) = 2$; and the Hermitian form for a state and an observable is $\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*}=\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$, whose doubled value is $2\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$.

## The State Space of the Informational Sector

A state of the informational sector is an element

$$
\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}\left(e_t + i\,\vec s_{\Psi}\right), \qquad \vec s_{\Psi} = r_1 \vec e_x + r_2 \vec e_y + r_3 \vec e_z, \quad \vec s_{\Psi} \in \mathbb{R}^3,
$$

of the Hermitian subspace $\mathbb{B}_{\Psi}$. The scalar part of $\tilde{Ϛ}_{\Psi}$ is real, its vector part is purely imaginary, and its doubled scalar part is

$$
2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}) = 1 .
$$

The state is positive precisely when the Bloch vector lies in the closed unit ball,

$$
\tilde{Ϛ}_{\Psi} \ge 0 \quad \Longleftrightarrow \quad |\vec s_{\Psi}| \le 1 ,
$$

so that the states form the **Bloch ball**; the pure states are its boundary sphere. A pure state is an idempotent,

$$
\tilde\Pi_{\mathrm{id},++}(\vec u) = \tfrac{1}{2}\left(e_t + i\,\vec u\right), \qquad |\vec u| = 1, \qquad \tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++} ,
,\qquad 
\tilde\Pi_{\mathrm{id},--}(\vec u) = \tfrac{1}{2}\left(e_t - i\,\vec u\right), \qquad |\vec u| = 1, \qquad \tilde\Pi_{\mathrm{id},--}^2 = \tilde\Pi_{\mathrm{id},--} ,
$$

and conversely every idempotent of $\mathbb{B}_{\Psi}$ has this form. The complementary idempotents are orthogonal and complete, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0$ and $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = e_t$.

### The Biquaternion Norm of a State

The biquaternion norm of the algebra is $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$. On the state it evaluates to a scalar multiple of the identity:

$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tilde{Ϛ}_{\Psi}\tilde{Ϛ}_{\Psi}^{\natural} = \left(\tfrac{1}{2}\right)^2 + \left(\tfrac{i r_1}{2}\right)^2 + \left(\tfrac{i r_2}{2}\right)^2 + \left(\tfrac{i r_3}{2}\right)^2 = \tfrac{1}{4}\left(1 - |\vec s_{\Psi}|^2\right)e_t .
$$

This single identity carries the geometry of the state space. The biquaternion norm is **positive** in the interior of the Bloch ball, **zero** on its boundary, and **negative** outside it, so that the state space is exactly the unit-weight slice of the future cone of the biquaternion norm. The boundary of the state space is the **zero-divisor cone**: the pure states are the elements of $\mathbb{B}_{\Psi}$ that fail to be invertible. The biquaternion norm therefore measures how far inside the cone a state lies, and its vanishing is the algebraic statement of purity.

Two further identities follow from the multiplication table and are used throughout. Squaring the state gives

$$
\tilde{Ϛ}_{\Psi}^2 = \tfrac{1}{4}\left(\left(1 + |\vec s_{\Psi}|^2\right)e_t + 2i\,\vec s_{\Psi}\right),
$$

because $(i\vec s_{\Psi})^2 = -\vec s_{\Psi}^2 = |\vec s_{\Psi}|^2 e_t$ and $(i\vec s_{\Psi})$ commutes with the scalar; and therefore the **deviation from idempotency** is a pure scalar,

$$
\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi} = \tfrac{1}{4}\left(|\vec s_{\Psi}|^2 - 1\right)e_t .
$$

Equivalently, the purity is

$$
2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}^2\right) = \tfrac{1}{2}\left(1 + |\vec s_{\Psi}|^2\right),
$$

so that purity and idempotency are the same condition, and the biquaternion norm, the deviation from idempotency, and the purity are three interpretations of the single number $|\vec s_{\Psi}|^2$.

## The Entropy Functional

### Existence of the Logarithm

The entropy functional is built from the algebra's logarithm. The logarithm of a biquaternion is defined as the inverse of the exponential, and the companion article *Biquaternion Elementary Functions* establishes the relevant fact: the logarithm exists exactly on the group of invertibles,

$$
\mathbb{B}^\times = \left\{\tilde{Q} \in \mathbb{B} : \langle\tilde{Q}\rangle_{\natural} \neq 0\right\},
$$

and on no larger set. The logarithm is not unique: its fibre is the set of all $L$ with $\exp L=\tilde{Q}$, described in *Biquaternion Elementary Functions*, §*The Domain and the Fibre*; for a positive state the spectral branch is the one that makes the entropy real. The proof is the polar decomposition $\tilde{Q} = R\exp(\Theta\vec u)$ with $R = \sqrt{\langle\tilde{Q}\rangle_{\natural}}$, which fails precisely when $\langle\tilde{Q}\rangle_{\natural} = 0$.

For the state this condition is transparent. A state in the interior of the Bloch ball has

$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}\left(1 - |\vec s_{\Psi}|^2\right)e_t \neq 0 \qquad (|\vec s_{\Psi}| < 1),
$$

so it is invertible and its logarithm exists. A **pure** state has $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = 0$: it is Non-Regular, a zero divisor, the logarithm does not exist there, and the entropy is defined on the boundary by continuity. The locus where the entropy functional is analytically singular is exactly the locus of purity, and that coincidence is the geometric content of the whole subject.

### Definition from the Spectral Decomposition

The logarithm of a state is evaluated with the idempotents. Writing $\vec u_s = \vec s_{\Psi}/|\vec s_{\Psi}|$ for a state with $\vec s_{\Psi} \neq 0$, the spectral decomposition of the state in its own basis is

$$
\tilde{Ϛ}_{\Psi} = \eta_{+}\, \tilde\Pi_{\mathrm{id},++}(\vec u_s) + \eta_{-}\, \tilde\Pi_{\mathrm{id},--}(\vec u_s), \qquad
\eta_{\pm} = \tfrac{1}{2}\left(1 \pm |\vec s_{\Psi}|\right),
$$

as one verifies directly from the definitions of the idempotents. The eigenvalues $\eta_{\pm}$ are the classical probabilities of the two pointer outcomes in the eigenbasis, they are non-negative for $|\vec s_{\Psi}| \le 1$, and they sum to one. The functional calculus of the algebra then gives

$$
\log\tilde{Ϛ}_{\Psi} = \left(\log\eta_{+}\right)\tilde\Pi_{\mathrm{id},++}(\vec u_s) + \left(\log\eta_{-}\right)\tilde\Pi_{\mathrm{id},--}(\vec u_s),
$$

which is the principal branch on the positive part of $\mathbb{B}_{\Psi}$; on the general algebra the logarithm is multivalued, and positivity of the state removes the ambiguity by fixing the branch. Multiplying and taking the scalar part, using $\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}) = \tfrac{1}{2},\quad \mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}) = \tfrac{1}{2}$, gives $\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}) = \tfrac{1}{2}(\eta_{+}\log\eta_{+} + \eta_{-}\log\eta_{-})$, and therefore

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}\right)
= -\eta_{+}\log\eta_{+} - \eta_{-}\log\eta_{-} .
$$

This is the **biquaternion entropy functional**. It is a real number, it is computed from the algebra's own product, logarithm and trace, and it is the classical Shannon entropy of the two-outcome distribution $(\eta_{+},\eta_{-})$ that the state induces in its eigenbasis. Written out in the Bloch radius it is the binary entropy function,

$$
\boxed{\;\mathcal{S}(\tilde{Ϛ}_{\Psi}) = h(|\vec s_{\Psi}|), \qquad
h(r_x) = -\frac{1+r_x}{2}\log\frac{1+r_x}{2} - \frac{1-r_x}{2}\log\frac{1-r_x}{2}\;},
$$

with the boundary values $h(0) = \ln 2$ and $h(1) = 0$.

The evaluation is stable under the same computation in the full algebra. For the interior state obtained by superposing two orthogonal pure states with equal weight, $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}\left(\tilde\Pi_{\mathrm{id},++}(\vec e_x) + \tilde\Pi_{\mathrm{id},++}(\vec e_y)\right)$, one has $\vec s_{\Psi} = \tfrac{1}{2}(\vec e_x + \vec e_y)$, $|\vec s_{\Psi}| = 1/\sqrt{2}$, and the two routes agree:

$$
\mathcal{S} = -2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}\right) = 0.4164955307\ldots,
$$

matching $h(1/\sqrt{2})$ to machine precision. The verification is on this superposition, that is, on an interior (mixed) state, where the logarithm is nonsingular and the two-outcome distribution is nontrivial.

### Elementary Properties

Three properties follow immediately and are worth recording, because they are the properties the coarse-grained entropy inherits.

**Range.** Since $0 \le \eta_{\pm} \le 1$ with $\eta_{+} + \eta_{-} = 1$, the functional is non-negative and bounded above:

$$
0 \le \mathcal{S}(\tilde{Ϛ}_{\Psi}) \le \ln 2 ,
$$

with the lower bound attained exactly on the pure states, $|\vec s_{\Psi}| = 1$, and the upper bound exactly at the maximally mixed state, $\vec s_{\Psi} = 0$, where $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}e_t$ and $\eta_{+} = \eta_{-} = \tfrac{1}{2}$.

**Symmetry.** The functional is unchanged by the exchange $\eta_{+} \leftrightarrow \eta_{-}$, equivalently by $\vec s_{\Psi} \mapsto -\vec s_{\Psi}$; both are the same classical distribution. It is a function of the radius alone, so it is invariant under every rotation of the Bloch ball.

**Concavity.** The binary entropy is concave in its argument, so $\mathcal{S}$ is concave along the Bloch radius: for a mixture $\tilde{Ϛ}_{\Psi} = p\tilde{Ϛ}_{\Psi,1} + (1-p)\tilde{Ϛ}_{\Psi,2}$,

$$
\mathcal{S}\!\left(p\tilde{Ϛ}_{\Psi,1} + (1-p)\tilde{Ϛ}_{\Psi,2}\right)
\;\ge\; p\,\mathcal{S}\!\left(\tilde{Ϛ}_{\Psi,1}\right) + (1-p)\,\mathcal{S}\!\left(\tilde{Ϛ}_{\Psi,2}\right),
$$

A mixture is never less entropic than the average of its constituents. This is the elementary form of the second law for the sector. The comparison is against the **average** and not against each constituent separately: mixing the maximally mixed state with a pure state in equal parts gives $\mathcal{S} = h(\tfrac{1}{2}) = 0.5623351$, which is below the $\ln 2 = 0.6931472$ of the maximally mixed state alone, so the mixture can have lower entropy than a particular constituent even though it can never have lower entropy than the mean.

The functional is measured in nats. The thermodynamic entropy is the same number, $\mathcal{S}_{\mathrm{th}} = \mathcal{S}$; the algebra supplies the dimensionless information content, and the unit is a convention of thermodynamics rather than of the algebra.

## The Entropy Is a Function of the Biquaternion Norm

The biquaternion norm of the state and the entropy of the state are not independent quantities. The biquaternion norm gives $|\vec s_{\Psi}|$ directly, and the entropy is a function of $|\vec s_{\Psi}|$; composing the two eliminates the Bloch vector and leaves a function of the biquaternion norm alone.

Inverting $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}(1-|\vec s_{\Psi}|^2)e_t$ gives

$$
|\vec s_{\Psi}| = \sqrt{1 - 4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}},
$$

and substituting into $\mathcal{S} = h(|\vec s_{\Psi}|)$ gives the central identity of the article:

$$
\boxed{\;\mathcal{S}(\tilde{Ϛ}_{\Psi}) = h\!\left(\sqrt{1 - 4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\right)\;}.
$$

The identity says that **the entropy of a state of the informational sector is a function of its biquaternion norm and of nothing else**. The biquaternion norm is the quantitatively meaningful invariant of the algebra; the entropy is a monotone reparametrisation of it. Three consequences are immediate, and they are the reason the identity is worth isolating.

First, the entropy vanishes exactly where the biquaternion norm vanishes. The condition $\mathcal{S}(\tilde{Ϛ}_{\Psi}) = 0$ is $|\vec s_{\Psi}| = 1$, which is $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = 0$, which is the statement that $\tilde{Ϛ}_{\Psi}$ is a zero divisor. **Zero entropy and the zero-divisor cone are the same locus.** The pure states are the informationless states, and the algebraic reason is that they are the non-invertible ones.

Second, the entropy is a strictly increasing function of the biquaternion norm on the positive cone. As the state moves inward from the boundary, $|\vec s_{\Psi}|$ falls, $\langle\cdot\rangle_{\natural}$ rises from zero to its maximum $\tfrac{1}{4}e_t$ at the centre, and the entropy rises from zero to $\ln 2$. Differentiating the boxed identity confirms the direction, $\partial\mathcal{S}/\partial\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = 2\,\mathrm{artanh}\,|\vec s_{\Psi}|/|\vec s_{\Psi}| > 0$. The biquaternion norm is therefore a measure of **depth inside the cone**, and the entropy is that depth expressed in information units.

Third, the entropy is invariant under every operation that preserves the biquaternion norm. In particular, it is invariant under the rotor conjugation of a reversible flow, which is the subject of a later section.

The same identity holds for a coarse-grained state, since a coarse-grained state is a state. If $Ξ$ is a coarse-graining and $\tilde{Ϛ}_{\Psi,Ξ} = Ξ(\tilde{Ϛ}_{\Psi})$ is its image, then

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi,Ξ}) = h\!\left(\sqrt{1 - 4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi,Ξ}\rangle_{\natural}}\right),
$$

so the whole information content of the coarse description is likewise carried by one scalar read from the biquaternion norm. This is what makes the coarse-grained entropy tractable: the second law for the sector reduces to a statement about the biquaternion norm of the image.

## Coarse-Graining on the Informational Sector

### What a Coarse-Graining Is

A coarse-graining is a description that remembers less. In the language of the sector it is a map

$$
Ξ : \mathbb{B}_{\Psi} \longrightarrow \mathbb{B}_{\Psi}, \qquad \tilde{Ϛ}_{\Psi} \longmapsto Ξ(\tilde{Ϛ}_{\Psi}),
$$

subject to four conditions, each of which has an operational interpretation.

- **Linearity.** $Ξ(a\tilde{Ϛ}_{\Psi,1} + b\tilde{Ϛ}_{\Psi,2}) = aΞ(\tilde{Ϛ}_{\Psi,1}) + bΞ(\tilde{Ϛ}_{\Psi,2})$ for real $a,b$. A coarse-graining of a mixture is the mixture of the coarse-grainings, because the description acts on the preparation rather than on the individual outcome.
- **Positivity, in the strong form of complete positivity.** The map must remain positive when the sector is described jointly with any reference system, which is the condition that distinguishes a physical operation from a merely positive map, as the companion article *Quantum Channels and the Reversible/Irreversible Dichotomy* develops.
- **Preservation of the scalar part.** $2\,\mathrm{Sc}(Ξ(\tilde{Ϛ}_{\Psi})) = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, so that a state is sent to a state. Equivalently the dual map fixes the identity, $Ξ^{*}(e_t) = e_t$.
- **Idempotency and unitality.** $Ξ \circ Ξ = Ξ$ and $Ξ(e_t) = e_t$. The first says that coarse-graining twice is coarse-graining once: once a distinction has been discarded, it cannot be discarded again. The second says that the maximally mixed state is already as coarse as the description can be, so it is fixed.

A linear, completely positive, idempotent, unital map that preserves the scalar part is a **conditional expectation**: it projects the state space onto the states of a commutative subalgebra, the subalgebra of the quantities the description retains. For a single qubit the commutative subalgebras of $\mathbb{B}$ are two-dimensional, generated by a pair of orthogonal idempotents, and the conditional expectation onto the subalgebra generated by $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$ is the fully dephasing map

$$
Ξ_{\vec u}(\tilde{Ϛ}_{\Psi}) = \tilde\Pi_{\mathrm{id},++}(\vec u)\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},++}(\vec u) + \tilde\Pi_{\mathrm{id},--}(\vec u)\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},--}(\vec u) .
$$

This is the map of the companion article *Decoherence as Idempotent Projection* at $p = 1$. On the Bloch vector it acts by

$$
\vec s_{\Psi} \longmapsto \left(\vec u\cdot\vec s_{\Psi}\right)\vec u,
$$

annihilating the component transverse to the axis and retaining the component along it. The image is the **diameter** of the Bloch ball along $\vec u$: the classical bit that the description retains.

### The Binary Limitation

It must be said plainly that a coarse-graining of a single qubit is **binary**. The reason is algebraic and not a shortcoming of the treatment: $\mathbb{B}_{\Psi}$ has only two orthogonal idempotents at a time, so a commutative subalgebra of $\mathbb{B}$ is at most two-dimensional, and a conditional expectation can retain at most one classical bit. A partition of the state space into three or more basis operators is not a conditional expectation of $\mathbb{B}$ and has no image in the sector; it requires the tensor product $\mathbb{B}^{\otimes n}$, whose states are treated in the sibling quantum category. What the single-qubit framework supplies is the *mechanism* of coarse-graining — the conditional expectation, its idempotency, its contraction of the ball — and the mechanism is what the entropy functional needs. The many-basis operator case is a matter of enlarging the algebra, not of changing the argument.

### A Partial Trace Is Not a Conditional Expectation

The map of the previous subsection is one of two kinds of coarse-graining, and the second must be named here because the rest of the corpus uses it. A **reduction** forgets a factor of a tensor product. On a chain of $N$ modes the algebra is $\mathbb{B}^{\otimes N}\cong M_{2^N}(\mathbb{C})$, and a state is reduced over the modes above $m$ by the partial trace

$$
\tilde{Ϛ}_{<m} = \mathrm{Tr}_{>m}\,\tilde{Ϛ},
\qquad
\mathrm{Tr}_{>m}\big(\mathrm{I}^{\otimes N}\big) = 2^{N-m}\,\mathrm{I}^{\otimes m},
$$

normalised so that $\mathrm{Tr}$ is $2\,\mathrm{Sc}$ on one factor. This is the map of [the area-law article](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html) and of the entanglement exercise, and it is not a conditional expectation.

Four properties separate the two, and the reduction fails three of them.

- **Not idempotent.** Applying $\mathrm{Tr}_{>m}$ twice reduces two different sets of modes, and there is no image to which the second application could return. Forgetting is not a projection.
- **Not unital.** It multiplies the identity by the dimension of what it discards, $2^{N-m}$, so the maximally mixed state of the whole is not sent to the maximally mixed state of the part. Only a reduction over a factor of dimension one would be unital, and no mode has dimension one.
- **Not commutative in its image.** The image of a reduction is again a full matrix algebra, $M_{2^m}(\mathbb{C})$, with all of its non-commuting structure intact. A conditional expectation destroys that structure by construction, and destroying it is what makes the image classical.

**The consequence is a scoping, not a defect.** The second law proved below is a statement about unital maps: its first step is the Kadison–Schwarz inequality, which needs $Ξ(e_t) = e_t$. A reduction does not satisfy the premise, so **no monotonicity follows for it in either direction**. Writing $\mathcal{S}(\tilde{Ϛ}) = -\mathrm{Tr}(\tilde{Ϛ}\log\tilde{Ϛ})$ for the entropy of a state on the whole chain, a reduction can raise the entropy of what it keeps and it can lower it:

| state | $\mathcal{S}$ of the whole | state after the reduction | $\mathcal{S}$ of the part |
|---|---:|---|---:|
| the singlet pure idempotent $\tilde\Pi_{\mathrm{id,sng}}$ | $0$ | $\tfrac12\mathrm{I}$ | $\ln 2 = 0.6931$ |
| $\tilde\Pi_{\mathrm{id,0}}\otimes\tfrac12\mathrm{I}$ | $\ln 2 = 0.6931$ | $\tilde\Pi_{\mathrm{id,0}}$ | $0$ |

The two rows are the same number read in opposite directions, and together they are the whole of the matter: a reduction is not an operation that can only lose information, because what it discards may itself be carrying the information.

The distinction is therefore not pedantic. Everything proved in this article concerns keeping a *description* and discarding a distinction within it. The reduction of a tensor factor discards a *system*, together with the ledger of where the entropy went — which is why a non-unital map that lowers entropy is called refrigeration above, and why the Wilsonian step, which is a reduction, needs a second law of its own. That law is stated in [the companion article](wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale.html), in relative entropy rather than in entropy, and the reason it must be is the unitality condition named in this subsection.

### The Coarse-Grained Entropy

With the coarse-graining fixed, the **coarse-grained entropy** is the entropy functional evaluated on the image,

$$
\mathcal{S}_{\mathrm{cg}}\!\left[\tilde{Ϛ}_{\Psi};Ξ\right] = \mathcal{S}\!\left(Ξ(\tilde{Ϛ}_{\Psi})\right) = -2\,\mathrm{Sc}\!\left(Ξ(\tilde{Ϛ}_{\Psi})\logΞ(\tilde{Ϛ}_{\Psi})\right).
$$

For the pointer conditional expectation $Ξ_{\vec u}$, the image is $\tilde{Ϛ}_{\Psi,\mathrm{cg}} = \tfrac{1}{2}(e_t + i(\vec u\cdot\vec s_{\Psi})\vec u)$, whose eigenvalues are

$$
p_\pm = \tfrac{1}{2}\left(1 \pm \vec u\cdot\vec s_{\Psi}\right),
$$

the classical probabilities of the two pointer outcomes. The coarse-grained entropy is therefore the binary Shannon entropy

$$
\boxed{\;\mathcal{S}_{\mathrm{cg}}\!\left[\tilde{Ϛ}_{\Psi};Ξ_{\vec u}\right] = -p_+\log p_+ - p_-\log p_- = h\!\left(|\vec u\cdot\vec s_{\Psi}|\right)\;}.
$$

This is the article's second main formula. It is the entropy of the classical record the coarse description keeps, and it is manifestly a function of the retained component of the Bloch vector alone.

## Monotonicity Under Coarse-Graining

### The Contraction

Coarse-graining cannot decrease the entropy. The proof has two steps, and both are standard.

The first step is that a unital, completely positive map that preserves the scalar part is a **contraction of the Bloch ball**. This is the Kadison–Schwarz inequality: for a unital completely positive map $Ξ$ one has $Ξ(\tilde{Q})^2 \leq Ξ(\tilde{Q}^2)$ in the matrix order. Taking twice the scalar part of both sides, and using preservation in the form $2\,\mathrm{Sc}(Ξ(\tilde{Q}^2)) = 2\,\mathrm{Sc}(\tilde{Q}^2)$,

$$
2\,\mathrm{Sc}\!\left(Ξ(\tilde{Q})^2\right) \le 2\,\mathrm{Sc}\!\left(Ξ(\tilde{Q}^2)\right) = 2\,\mathrm{Sc}\!\left(\tilde{Q}^2\right),
$$

and with $\tilde{Q} = \tilde{Ϛ}_{\Psi}$ this is the purity inequality $2\,\mathrm{Sc}(Ξ(\tilde{Ϛ}_{\Psi})^2) \le 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2)$. By the purity formula $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2) = \tfrac{1}{2}(1+|\vec s_{\Psi}|^2)$ this is exactly

$$
|\vec s_{\Psi,Ξ}| \le |\vec s_{\Psi}| ,
$$

the statement that the map does not push a state outward. Equivalently, and in the form used for classical mechanics, every completely positive map that preserves the scalar part is a contraction in the trace distance, a metric built from the matrix trace of the absolute value, and for a qubit the trace distance between two states is half the Euclidean distance between their Bloch vectors; the contraction of the metric and the contraction of the radius are the same statement.

The second step is the monotonicity of the entropy as a function of the radius, established above: $h$ is decreasing on $[0,1]$. Composing the two,

$$
\mathcal{S}\!\left(Ξ(\tilde{Ϛ}_{\Psi})\right) = h\!\left(|\vec s_{\Psi,Ξ}|\right) \ge h\!\left(|\vec s_{\Psi}|\right) = \mathcal{S}\!\left(\tilde{Ϛ}_{\Psi}\right),
$$

or, in one line,

$$
\boxed{\;\mathcal{S}\!\left(Ξ(\tilde{Ϛ}_{\Psi})\right) \ge \mathcal{S}\!\left(\tilde{Ϛ}_{\Psi}\right)\;}
$$

for every coarse-graining $Ξ$. **Coarse-graining never creates information; it can only fail to retain it.** The inequality is strict unless the state already lies in the image of $Ξ$, so a genuine coarse-graining strictly increases the entropy of every state outside its image.

The restriction to unital maps matters and is worth naming. A completely positive map that preserves the scalar part and is *not* unital can lower the entropy of the state — that is refrigeration, which exports entropy to an environment — and such a map is not a coarse-graining in the sense used here. A coarse-graining discards distinctions *within* the description and keeps no ledger of what it exported; the environment, and with it the full accounting of the second law, is the subject of the companion articles *Landauer's Principle and the Material–Informational Exchange in Biquaternionic Form* and *Maxwell's Demon and the Informational Sector in Biquaternionic Form*.

### The Dephasing Family and Its Rate

The dephasing channel of the companion article *Decoherence as Idempotent Projection* interpolates between the identity and the coarse-graining. At strength $p \in [0,1]$ along $\vec u$ it acts by

$$
\vec s_{\Psi} \longmapsto \vec s_{\Psi,\mathrm{cg}} = (1-p)\,\vec s_{\Psi} + p\left(\vec u\cdot\vec s_{\Psi}\right)\vec u,
$$

so that

$$
|\vec s_{\Psi,\mathrm{cg}}|^2 = \left(\vec u\cdot\vec s_{\Psi}\right)^2 + (1-p)^2\left(|\vec s_{\Psi}|^2 - \left(\vec u\cdot\vec s_{\Psi}\right)^2\right) \le |\vec s_{\Psi}|^2 ,
$$

with equality only at $p=0$, or for states already on the axis. The entropy therefore increases monotonically with $p$ from $\mathcal{S}(\tilde{Ϛ}_{\Psi})$ to $h(|\vec u\cdot\vec s_{\Psi}|)$, and it is maximised over the axis by the choice $\vec u \perp \vec s_{\Psi}$, which discards the state entirely and returns $\ln 2$.

In continuous time, with the transverse component decaying as $\exp(-\Gamma r'_t)$ and the axial component fixed, the Bloch radius is, in steps of the material length $r'_t=t'$ — so $\Gamma$ is a decay per unit length and the per-second decay is $\Gamma$ — and the derivative below is taken in that same parameter on both sides:

$$
s(r'_t) = \sqrt{s_\parallel^2 + s_\perp(r'_t)^2}, \qquad s_\perp(r'_t) = \exp(-\Gamma r'_t)s_\perp(0),
$$

where $s_\parallel = \vec u\cdot\vec s_{\Psi}(0)$ is the fixed axial component and $s_\perp(r'_t)$ is the **instantaneous** transverse component, and the entropy production rate is

$$
\frac{d}{dr'_t}\mathcal{S}\!\left(\tilde{Ϛ}_{\Psi}(r'_t)\right)
= -\left(ds/dr'_t\right)(r'_t)\,\mathrm{artanh}\,s(r'_t)
= \Gamma\,\frac{s_\perp(r'_t)^2}{s(r'_t)}\,\mathrm{artanh}\,s(r'_t) \;\ge\; 0 ,
$$

using $\frac{dh}{ds}(s) = -\mathrm{artanh}\,r$ and $\left(ds/dr'_t\right)(r'_t) = -\Gamma s_\perp(r'_t)^2/s(r'_t)$. The rate is supported by the instantaneous transverse component, since it is $s_\perp(r'_t)$ that carries the contraction; the initial component alone would overstate the rate at every $r'_t > 0$.

The distinction matters as soon as the state has an axial part. Take $\vec s_{\Psi} = (0.3, 0.4, 0.5)$ with $\vec u = \vec e_z$ and $\Gamma = 0.7$, so that $s_\parallel = 0.5$ and $s_\perp(0) = 0.5$: at $r'_t = 1$ the finite-difference derivative is $0.0487233141$ and $\Gamma s_\perp(r'_t)^2\,\mathrm{artanh}\,s(r'_t)/s(r'_t) = 0.0487233141$, whereas the same expression with $s_\perp(0)$ in place of $s_\perp(r'_t)$ gives $0.1975827817$. On the state of the earlier checks, $\vec s_{\Psi} = \tfrac{1}{2}(\vec e_x+\vec e_y)$ with $\vec u = \vec e_z$, the axial part vanishes, $s_\perp(r'_t) = s(r'_t)$, and at $r'_t = 0$ the rate is $\Gamma\,r\,\mathrm{artanh}\,r = 0.4362576681$; that case cannot separate the two interpretations, which is why the state with $s_\parallel \neq 0$ is the decisive check.

The rate is positive and it vanishes when the transverse component vanishes. It also vanishes at the maximally mixed state, since there $s_\perp(r'_t) \le s(r'_t) \to 0$ and $\mathrm{artanh}\,s(r'_t) \to 0$ together. It **diverges on the boundary sphere off the pointer axis**, where $\mathrm{artanh}\,r$ blows up while the transverse component stays positive: a state that is nearly pure and nearly orthogonal to the pointer axis has the most information left to lose, and it loses that information fastest. The extremum of the rate over the ball is therefore at purity, not at maximal mixing: the rate is zero at the maximally mixed state and grows without bound as the pure sphere is approached away from the axis, so it is unbounded above over the ball and has no finite maximum.

## Fine and Coarse: Liouville and the Second Law

The distinction between the two values of the functional is now exact, and it is the classical content of the subject.

**Reversible flow preserves the fine-grained entropy.** A reversible evolution of the sector is a matrix-unitary rotor conjugation,

$$
\tilde{Ϛ}_{\Psi}(r'_t) = \tilde Q(r'_t)\,\tilde{Ϛ}_{\Psi}(0)\,\tilde Q(r'_t)^{*}, \qquad \tilde Q(r'_t)\tilde Q(r'_t)^{*} = e_t .
$$

Such a map is an automorphism of the algebra; it rotates the Bloch vector without changing its length, $|\vec s_{\Psi}(r'_t)| = |\vec s_{\Psi}(0)|$. Consequently

$$
\mathcal{S}\!\left(\tilde{Ϛ}_{\Psi}(r'_t)\right) = \mathcal{S}\!\left(\tilde{Ϛ}_{\Psi}(0)\right),
$$

and the biquaternion norm is likewise invariant. This is the biquaternion form of **Liouville's theorem**: the fine-grained description carries a constant amount of information, and the reversible flow merely permutes it. The companion article *Similitudes Between Biquaternion Rotors and Hamiltonian Flow* develops the generator-level correspondence between the rotor and the Hamiltonian flow; the conservation of the biquaternion norm is the invariant that the correspondence preserves.

**Coarse-graining produces the increase.** If a fixed coarse-graining $Ξ$ is applied to the state of a reversible flow $\tilde{Ϛ}_{\Psi}(r'_t) = \tilde Q(r'_t)\tilde{Ϛ}_{\Psi}(0)\tilde Q(r'_t)^{*}$, the entropy of the coarse description,

$$
\mathcal{S}_{\mathrm{cg}}(r'_t) = \mathcal{S}\!\left(Ξ(\tilde{Ϛ}_{\Psi}(r'_t))\right) \ge \mathcal{S}\!\left(\tilde{Ϛ}_{\Psi}(r'_t)\right) = \mathcal{S}\!\left(\tilde{Ϛ}_{\Psi}(0)\right),
$$

is at least the fine-grained value at every instant, but it need not grow with $r'_t$: the rotor can carry the transverse component onto the pointer axis and back, and the coarse-grained entropy then oscillates with no trend. A single application of $Ξ$ raises the entropy once and then leaves it fixed, since $Ξ$ is idempotent. Neither a reversible flow nor a fixed coarse-graining produces a *monotone* increase on its own; what produces one is a **one-parameter family of contractions** applied along the flow. The dephasing semigroup is the canonical example — it is the curve $Ξ_{p(r'_t)}$ from the identity at $r'_t=0$ towards the pointer coarse-graining as $r'_t\to\infty$ — and for it the entropy of the evolving state rises monotonically. Both the flow and the contraction are needed for the inequality to bite, and the second law of the sector is a statement about the pair. This is exactly the classical structure of the Gibbs and Boltzmann entropies, now written with the algebra's own instruments.

The dephasing rate makes the statement quantitative: the fine-grained value $\mathcal{S}(\tilde{Ϛ}_{\Psi}(0))$ is the conserved reference, the evolving state's entropy increases at rate $\Gamma\,(s_\perp(r'_t)^2/s(r'_t))\,\mathrm{artanh}\,s(r'_t)$, and the total production over an infinite time is $h(|\vec u\cdot\vec s_{\Psi}(0)|) - h(|\vec s_{\Psi}(0)|)$, the entropy of the retained classical bit less the entropy of the state.

## Preparations, Partitions, and the Least Coarse Description

There is one further relation between the fine and coarse interpretations, and it explains why the fine-grained value is the right reference. A **preparation** of a state is an ensemble of pure states with weights,

$$
\tilde{Ϛ}_{\Psi} = \sum_a w_a\, \tilde Q_{\mathrm{id}}(\vec u_a), \qquad w_a \ge 0, \quad \sum_a w_a = 1 ,
$$

so that $\vec s_{\Psi} = \sum_a w_a \vec u_a$. The Shannon entropy of the preparation is $H(w) = -\sum_a w_a\log w_a$. The standard theorem on ensembles with a common density matrix states that

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi}) \le H(w) ,
$$

with equality exactly for the spectral ensemble, whose states are the two idempotents $\tilde\Pi_{\mathrm{id},++}(\vec u_s),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_s)$ with weights $\eta_{\pm}$. The fine-grained entropy is therefore the **minimum over preparations** — the least coarse description the state admits. A partition of the pure-state sphere into basis operators is one preparation among many; merging basis operators lowers $H$ but changes the mean state, so the comparison is not between $H$ and the entropy of the *same* state. The invariant entropy of the state is the infimum, and the coarse-grained entropies are the values above it.

The identity is verified on the three-point ensemble

$$
w = (0.5,\,0.3,\,0.2), \qquad \vec u = (\vec e_x,\,\vec e_y,\,-\vec e_z),
$$

for which $\vec s_{\Psi} = 0.5\,\vec e_x + 0.3\,\vec e_y - 0.2\,\vec e_z$, $|\vec s_{\Psi}| = 0.6164414$, $\mathcal{S} = 0.4887927$, and the refinement entropy is $H = 1.0296530$, above the invariant value as the theorem requires. Merging the first two members — the pair with no $\vec e_z$ component, which the partition by the sign of the third component places in the positive basis operator — into a single basis operator of combined weight $0.8$ replaces the ensemble by the two-basis operator preparation $\{\vec e_x,\vec e_y\}\mid\{-\vec e_z\}$ with weights $(0.8,\,0.2)$ and states $(\vec u_+,-\vec e_z)$, where $\vec u_+ = (0.5\,\vec e_x+0.3\,\vec e_y)/\sqrt{0.34}$. That ensemble assembles a **different** state, of radius $\sqrt{0.68} = 0.8246211$ and entropy $0.2971592$, and against *its own* invariant value the merged entropy is again the larger, $H = 0.5004024 > 0.2971592$. Merging lowers $H$ — from $1.0296530$ to $0.5004024$ — and moves the assembled state outward, so the two ends of the comparison both change; the bound holds at either level, and what it does not license is reading the merged $H$ against the entropy of the unmerged state.

The framework's own coarse-grainings sit in this picture as the conditional expectations: the coarsest description of a state along an axis retains the single classical bit $(\vec u\cdot\vec s_{\Psi})$, and its entropy $h(|\vec u\cdot\vec s_{\Psi}|)$ is the largest value among the conditional expectations, attained by the axis orthogonal to the state.

## What Is Derived and What Is Imported

**Derived from the algebra.** The entropy functional $\mathcal{S}(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$ itself, its evaluation in the spectral decomposition, and its identification with the classical entropy of the two-outcome pointer distribution; the existence of the logarithm on the interior of the Bloch ball and its failure on the pure states; the identity $\mathcal{S} = h(\sqrt{1 - 4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}})$, which makes the entropy a function of the biquaternion norm and locates the zero-entropy states exactly on the zero-divisor cone; the invariance of the functional under reversible rotor flow; the form of the coarse-grained conditional expectation and its action $\vec s_{\Psi}\mapsto(\vec u\cdot\vec s_{\Psi})\vec u$; and the entropy production rate of continuous dephasing. Each of these is an identity of the algebra, checked by expanding in the basis and, where numerical, on an interior superposition rather than a single pure state.

**Imported from standard physics and standard mathematics.** The Kadison–Schwarz contraction of unital completely positive maps, and hence the monotonicity of the entropy under a coarse-graining; the classification of conditional expectations onto commutative subalgebras; the minimum-ensemble theorem $\mathcal{S}(\tilde{Ϛ}_{\Psi}) = \min_w H(w)$; and the identification of the dimensionless functional with the physical thermodynamic entropy, the conversion between them being one. None of these is re-derived here; they are transcribed, and they are the same theorems that give the Gibbs and Boltzmann entropies their classical meaning.

**Not supplied.** The framework does not select which coarse-graining is physically realised; the pointer axis $\vec u$ is an input to the conditional expectation, not an output of it, for the reason given in the companion article *Decoherence as Idempotent Projection*. It does not derive a dynamics for the environment, and therefore does not derive the rate $\Gamma$. It does not, on a single qubit, support a partition into more than two basis operators. And it predicts no departure from the classical entropy accounting it reformulates.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis of the coarse-graining, and the projection read is the cell the state falls in.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

A coarse-graining of the informational sector is a conditional expectation $Ξ$ on $\mathbb{B}_{\Psi}$: linear, completely positive, idempotent, unital, and preserving the scalar part. For a single qubit it is the projection onto the states of a commutative subalgebra, and its canonical form is the fully dephasing map along an axis $\vec u$, whose action on the Bloch vector is $\vec s_{\Psi}\mapsto(\vec u\cdot\vec s_{\Psi})\vec u$.

The **biquaternion entropy functional** is

$$
\boxed{\;\mathcal{S}(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}\right)
= -\eta_{+}\log\eta_{+} - \eta_{-}\log\eta_{-} = h(|\vec s_{\Psi}|),
\qquad \eta_{\pm} = \tfrac{1}{2}\left(1\pm|\vec s_{\Psi}|\right)\;},
$$

with $0 \le \mathcal{S} \le \ln 2$. It is computed from the algebra's logarithm, which exists exactly on the group of invertibles, that is, on the interior of the Bloch ball: the pure states are the zero divisors, and the entropy is singular there and vanishes there.

The functional depends on the state only through its biquaternion norm. With $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}(1-|\vec s_{\Psi}|^2)e_t$,

$$
\mathcal{S}(\tilde{Ϛ}_{\Psi}) = h\!\left(\sqrt{1 - 4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\right),
$$

so the entropy vanishes exactly on the null (zero-divisor) cone, is maximal at the maximally mixed state, and measures the depth of the state inside the future cone. The natural invariant of the algebra and the information content of the state are one quantity in two interpretations.

The **coarse-grained entropy** is the functional evaluated on the image, $\mathcal{S}(Ξ(\tilde{Ϛ}_{\Psi}))$; for the pointer conditional expectation it is the binary Shannon entropy $h(|\vec u\cdot\vec s_{\Psi}|)$. Since a unital completely positive map contracts the Bloch ball, $|\vec s_{\Psi,Ξ}|\le|\vec s_{\Psi}|$, the coarse-grained entropy never falls below the fine-grained one, with equality only for states already in the image. The fine-grained entropy is invariant under reversible rotor flow — the biquaternion form of Liouville's theorem — and the increase appears only when a flow and a coarse-graining are composed. That composition is the second law of the sector.

The fine-grained value is also the minimum over all preparations of the state, $\mathcal{S}(\tilde{Ϛ}_{\Psi}) = \min_w H(w)$, so it is the least coarse description the state admits and the correct reference for the accounting. The framework supplies the functional, its geometry, and its monotonicity; it does not supply the pointer axis, the environment, or the rate, and it predicts nothing beyond the classical entropy accounting it reformulates.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Hermitian (informational) and anti-Hermitian (material) subspaces |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary, $i^2 = -1$ |
| $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t + i\vec s_{\Psi})$ | State of the informational sector, Bloch vector $\vec s_{\Psi}$ |
| $\tilde\Pi_{\mathrm{id},++}(\vec u) = \tfrac{1}{2}(e_t + i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u) = \tfrac{1}{2}(e_t - i\vec u)$ | Idempotent (pure state, rank one) |
| $\eta_{\pm} = \tfrac{1}{2}(1\pm\lvert\vec s_{\Psi}\rvert)$ | Eigenvalues (pointer probabilities) of the state |
| $2\,\mathrm{Sc}(\tilde{Q})$, $2\,\mathrm{Sc}(e_t)=2$ | Doubled scalar part |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ | Biquaternion norm |
| $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}(1-\lvert\vec s_{\Psi}\rvert^2)e_t$ | Biquaternion norm of a state |
| $\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi} = \tfrac{1}{4}(\lvert\vec s_{\Psi}\rvert^2-1)e_t$ | Deviation from idempotency (mixedness) |
| $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2) = \tfrac{1}{2}(1+\lvert\vec s_{\Psi}\rvert^2)$ | Purity |
| $\log\tilde{Ϛ}_{\Psi} = (\log\eta_{+})\tilde\Pi_{\mathrm{id},++}(\vec u_s) + (\log\eta_{-})\tilde\Pi_{\mathrm{id},--}(\vec u_s)$ | Logarithm of a state, $\lvert\vec s_{\Psi}\rvert<1$ |
| $\mathcal{S}(\tilde{Ϛ}_{\Psi}) = -2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi}) = h(\lvert\vec s_{\Psi}\rvert)$ | Biquaternion entropy functional |
| $h(x) = -\tfrac{1+x}{2}\log\tfrac{1+x}{2} - \tfrac{1-x}{2}\log\tfrac{1-x}{2}$ | Binary entropy function |
| $\mathcal{S} = h\!\left(\sqrt{1-4\,\mathrm{Sc}\,\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}}\right)$ | Entropy as a function of the biquaternion norm |
| $Ξ$ | Coarse-graining (conditional expectation) |
| $Ξ_{\vec u}(\tilde{Ϛ}_{\Psi}) = \tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},--}$ | Pointer coarse-graining along $\vec u$ |
| $\vec s_{\Psi}\mapsto(\vec u\cdot\vec s_{\Psi})\vec u$ | Action of the pointer coarse-graining |
| $\mathcal{S}_{\mathrm{cg}}[\tilde{Ϛ}_{\Psi};Ξ] = \mathcal{S}(Ξ(\tilde{Ϛ}_{\Psi}))$ | Coarse-grained entropy |
| $\mathcal{S}_{\mathrm{cg}} = h(\lvert\vec u\cdot\vec s_{\Psi}\rvert)$ | Coarse-grained entropy, pointer basis |
| $s_\parallel = \vec u\cdot\vec s_{\Psi}$, $s_\perp(r'_t) = \exp(-\Gamma r'_t)s_\perp(0)$, $s(r'_t)^2 = s_\parallel^2 + s_\perp(r'_t)^2$ | Axial and instantaneous transverse components of the dephasing flow |
| $\vec s_{\Psi}\mapsto(1-p)\vec s_{\Psi} + p(\vec u\cdot\vec s_{\Psi})\vec u$ | Dephasing at strength $p\in[0,1]$ |
| $d\mathcal{S}/dr'_t = \Gamma (s_\perp(r'_t)^2/s(r'_t))\,\mathrm{artanh}\,s(r'_t)$ | Entropy production rate of continuous dephasing (instantaneous $s_\perp$) |
| $\tilde Q(r'_t)$, $\tilde Q\tilde Q^{*} = e_t$ | Matrix-$*$-unitary rotor (reversible flow) |
| $H(w) = -\sum_a w_a\log w_a$ | Preparation entropy |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- [Biquaternion Elementary Functions](../articles_maths/biquaternion-elementary-functions.html), for the logarithm, its domain and the fibre of the exponential.
- C. E. Shannon, "A mathematical theory of communication," *Bell System Technical Journal* **27** (1948) 379–423, for the entropy of a coarse description and its properties.
- E. T. Jaynes, "Gibbs vs Boltzmann entropies," *American Journal of Physics* **33** (1965) 391–398, for the fine-grained and coarse-grained entropies of classical statistical mechanics.
- E. T. Jaynes, "Information theory and statistical mechanics," *Physical Review* **106** (1957) 620–630, for entropy as missing information.
- A. Wehrl, "General properties of entropy," *Reviews of Modern Physics* **50** (1978) 221–260, for the monotonicity and concavity of entropy functionals.
- L. D. Landau and E. M. Lifshitz, *Statistical Physics* (Pergamon, 1980), for the coarse-grained entropy and its increase in classical systems.
- M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the spectral entropy, the minimum-ensemble theorem, and the data-processing inequality.
- A. Peres, *Quantum Theory: Concepts and Methods* (Kluwer, 1995), for the Bloch-ball geometry of states and the geometry of entropy.
- D. Petz, *Quantum Information Theory and Quantum Statistics* (Springer, 2008), for conditional expectations, coarse-graining maps, and the monotonicity of entropy.
- R. Balian, "Information in statistical physics," *Studies in History and Philosophy of Modern Physics* **36** (2005) 323–353, for the distinction between the fine-grained and coarse-grained descriptions.
