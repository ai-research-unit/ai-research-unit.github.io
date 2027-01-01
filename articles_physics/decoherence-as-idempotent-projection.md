# __Decoherence as Idempotent Projection__

----> <a href="../articles_physics_simplified/decoherence-as-idempotent-projection_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion framework identifies the **pure states** of a qubit with the **idempotents** of the Hermitian subspace $\mathbb{B}_{\Psi}$: those elements $\tilde Q_{\mathrm{id}}$ satisfying $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$. A mixed state is a positive element normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ (scalar part one half) that is *not* idempotent, and the amount by which it fails to be idempotent is a single scalar, the scalar part of $\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi}$. **Decoherence** — the loss of the phase relations between the components of a superposition — is therefore, in this language, the deformation of an idempotent into a non-idempotent positive normalised element. That deformation is the subject of this article.

The title couples "idempotent" to "projection", and the coupling is not innocent. Two different objects can be called an idempotent projection, and they are not the same:

1. An **idempotent element** of the algebra: an operator $\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$. Its action on a state, $\tilde{Ϛ}_{\Psi} \mapsto \tilde Q_{\mathrm{id}}\tilde{Ϛ}_{\Psi}\tilde Q_{\mathrm{id}}$ (followed by normalization), is a projective measurement. A pure state is such an element, by definition.
2. An **idempotent channel**: a map $Ξ$ on the state space with $Ξ \circ Ξ = Ξ$. This is a statement about an *operation*, not about an element.

A pure state satisfies the first condition by definition. The dephasing channel satisfies the second condition only in one limit, at full strength. For partial dephasing, dephasing twice is *not* the same as dephasing once: $Ξ_p \circ Ξ_p = Ξ_{2p - p^2} \neq Ξ_p$ whenever $0 < p < 1$. Since decoherence as a physical process is generically partial, the honest interpretation of the title is:

> **Decoherence destroys the idempotency of a state, and it is itself an idempotent projection only in the fully decohered limit. At every intermediate strength it is a contractive, information-losing channel, not a projection.**

Making that distinction exact — saying precisely where the projection metaphor holds and where it fails — is the spine of this article. The framework supplies the vocabulary for the distinction; it does not license the stronger claim that the title, read naively, would make.

The article applies the dephasing channel derived in the companion article *Quantum Channels and the Reversible/Irreversible Dichotomy*. It does not re-derive that channel: the Kraus form, the Bloch-vector formula, and the limiting cases are taken from that article and used. The treatment is operational throughout: the states and channels are elements of and maps on $\mathbb{B}_{\Psi}$, in the sense of *Quantum Physics in Biquaternionic Form*, and the interpretive hypothesis that $\mathbb{B}_{\Psi}$ is a distinct physical sector is not required for anything below. The relation to *The Quantum–Classical Divide in the Biquaternion Framework* is taken up in a dedicated section.

The article proceeds as follows: the idempotent characterization of pure states and the mixedness scalar; the dephasing channel and its effect on idempotency; the trajectory from the Bloch sphere into the ball; the two-sided answer to the title's question; the pointer basis and einselection; the relation to the quantum–classical divide; the decoherence-free singlet under collective noise, and the correction of a common overstatement of that immunity; and an explicit account of what the framework does and does not explain.

## The Idempotent and the State

A state of the informational sector is an element of the Hermitian subspace

$$
\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}\left(e_t + i\,\vec s_{\Psi}\right), \qquad \vec s_{\Psi} \in \mathbb{R}^3,
$$

with positivity equivalent to $|\vec s_{\Psi}| \leq 1$. The states form the **Bloch ball**, and the normalisation is $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}) = 1$.

A state is **pure** if and only if it is an idempotent:

$$
\tilde{Ϛ}_{\Psi}^2 = \tilde{Ϛ}_{\Psi} \qquad \Longleftrightarrow \qquad |\vec s_{\Psi}| = 1 .
$$

For $\vec s_{\Psi} \neq 0$ the pure state is the rank-one Hermitian idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_s) = \tfrac{1}{2}(e_t + i\vec u_s)$, with $\vec u_s = \vec s_{\Psi}/|\vec s_{\Psi}|$ a unit pure real quaternion; the complementary idempotent $\tilde\Pi_{\mathrm{id},--}(\vec u_s) = \tfrac{1}{2}(e_t - i\vec u_s)$ corresponds to the antipodal point. The pure states are the boundary sphere of the Bloch ball, which is also the normalised slice of the future light cone of the biquaternion norm, since

$$
\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac{1}{4}\left(1 - |\vec s_{\Psi}|^2\right)e_t .
$$

For a general state, a direct expansion gives

$$
\tilde{Ϛ}_{\Psi}^2 = \tfrac{1}{4}\left(\left(1 + |\vec s_{\Psi}|^2\right)e_t + 2i\,\vec s_{\Psi}\right),
$$

and therefore the **deviation from idempotency** is a pure scalar:

$$
\boxed{\;\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi} = \tfrac{1}{4}\left(|\vec s_{\Psi}|^2 - 1\right)e_t\;} .
$$

This is the central identity for the present subject. It says that all the mixedness of a qubit state is carried by a single real number, $\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi}) = \tfrac14(|\vec s_{\Psi}|^2 - 1) \leq 0$, which vanishes exactly on the pure states. Equivalently, the **purity** is

$$
2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2) = \tfrac{1}{2}\left(1 + |\vec s_{\Psi}|^2\right),
$$

so that purity and idempotency are the same condition: $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2) = 1 \Leftrightarrow \tilde{Ϛ}_{\Psi}^2 = \tilde{Ϛ}_{\Psi}$.

In these terms, decoherence is not the destruction of a vector in a Hilbert space, nor the diagonalization of a matrix by fiat. It is a definite algebraic deformation: it moves the scalar $\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi})$ away from zero, equivalently shrinks $|\vec s_{\Psi}|$ below one, equivalently drives the state off the zero-divisor cone of $\mathbb{B}_{\Psi}$ and into its interior. The pure state was an idempotent; the decohered state is a positive element normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ (scalar part one half) that is not. What remains to be seen is what kind of operation performs this deformation, and in what sense, if any, that operation is itself a projection.

## The Dephasing Channel

The companion article *Quantum Channels and the Reversible/Irreversible Dichotomy* constructs the canonical coherence-destroying channel and works out its properties. We recall its results and apply them.

Let $\vec u$ be a unit pure real quaternion and let

$$
\tilde\Pi_{\mathrm{id},++}(\vec u) = \tfrac{1}{2}\left(e_t + i\vec u\right), \qquad
\tilde\Pi_{\mathrm{id},--}(\vec u) = \tfrac{1}{2}\left(e_t - i\vec u\right)
$$

be the complementary idempotents along $\vec u$. For $p \in [0,1]$ the **dephasing channel** along $\vec u$ is

$$
Ξ_{\mathrm{deph},p}(\tilde{Ϛ}_{\Psi})
= (1-p)\,\tilde{Ϛ}_{\Psi}
+ p\left(\tilde\Pi_{\mathrm{id},++}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},--}\right).
$$

It is completely positive and trace preserving, with Kraus operators

$$
\tilde M_{\mathrm{kraus},0} = \sqrt{1-p}\,e_t, \qquad
\tilde M_{\mathrm{kraus},1} = \sqrt{p}\,\tilde\Pi_{\mathrm{id},++}(\vec u), \qquad
\tilde M_{\mathrm{kraus},2} = \sqrt{p}\,\tilde\Pi_{\mathrm{id},--}(\vec u),
$$

whose normalization $\sum_l \tilde M_{\mathrm{kraus},l}^{*} \tilde M_{\mathrm{kraus},l} = (1-p)e_t + p(\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}) = e_t$ holds because the idempotents are Hermitian and complementary. The channel is **unital**: it fixes the maximally mixed state $\tilde{Ϛ}_{\Psi} = \tfrac12 e_t$, so it is not a depolarizing map that pushes states toward the centre; it is a map that pushes them toward an *axis*.

On the Bloch vector the channel acts by

$$
\boxed{\;\vec s_{\Psi} \;\longmapsto\; \vec s_{\Psi,2} = (1-p)\,\vec s_{\Psi} + p\,(\vec u\cdot\vec s_{\Psi})\,\vec u\;}.
$$

The component of $\vec s_{\Psi}$ along $\vec u$ is untouched; the transverse component is multiplied by $1-p$. In the eigenbasis of $\vec u$, this is exactly the statement that the diagonal entries of the density matrix — the **populations** — are preserved, while the off-diagonal entries — the **coherences** — are scaled by $1-p$. Equivalently, the coherence is the pair of transverse Bloch components, which are the expectation values $2\langle i\vec e_{\imath},\tilde{Ϛ}_{\Psi}\rangle_{*}$ of the two scalar-free observables $i\vec e_{\imath}$ with $\vec e_{\imath}\perp\vec u$.

### Composition, and the Failure of Idempotency

The channel's effect on the Bloch vector is linear in $\vec s_{\Psi}$, with eigenvector $\vec u$ of eigenvalue $1$ and two-dimensional transverse eigenspace of eigenvalue $1-p$. Composing two dephasing channels along the same axis therefore multiplies the transverse eigenvalues:

$$
\boxed{\;Ξ_{\mathrm{deph},p} \circ Ξ_{\mathrm{deph},q} = Ξ_{\mathrm{deph},p + q - pq}\;},
$$

since $1 - (p+q-pq) = (1-p)(1-q)$. In particular, for equal strengths,

$$
Ξ_{\mathrm{deph},p} \circ Ξ_{\mathrm{deph},p} = Ξ_{\mathrm{deph},2p - p^2}.
$$

Hence

$$
\boxed{\;Ξ_{\mathrm{deph},p} \text{ is idempotent} \quad \Longleftrightarrow \quad 2p - p^2 = p \quad \Longleftrightarrow \quad p \in \{0,1\}\;}.
$$

Only the identity ($p=0$) and **full dephasing** ($p=1$) are idempotent. Every intermediate strength is not. This is the precise sense in which the title's phrase has to be qualified. Dephasing once is not the same as dephasing twice unless the dephasing is complete; dephasing twice is dephasing harder, with effective strength $2p - p^2 > p$. The operation is a **contraction** toward the pointer axis, and a contraction is not a projection.

The same conclusion in continuous time: if the coherence decays exponentially, $1 - p(r'_t) = \exp(-\Gamma r'_t)$ with rate $\Gamma$, then the channels form a one-parameter semigroup,

$$
Ξ_{\mathrm{deph},p(r'_{t,1})} \circ Ξ_{\mathrm{deph},p(r'_{t,2})} = Ξ_{\mathrm{deph},p(r'_{t,1} + r'_{t,2})},
$$

and the semigroup is idempotent only at the two ends, $r'_t = 0$ and $r'_t = \infty$. Physical decoherence always sits somewhere in between.

### The Fully Dephased Limit

At $p = 1$ the channel becomes

$$
\boxed{\;Ξ_{\mathrm{deph},1}(\tilde{Ϛ}_{\Psi}) = \tfrac{1}{2}\left(e_t + i\,(\vec u\cdot\vec s_{\Psi})\,\vec u\right)\;}.
$$

Its image is the **diameter** of the Bloch ball along $\vec u$: the set of states with $\vec s_{\Psi} \parallel \vec u$. It is non-$*$-unitary and it is idempotent, $(Ξ_{\mathrm{deph},1})^2 = Ξ_{\mathrm{deph},1}$. It is also **measure-and-forget**: measuring the observable $\alpha = i\vec u$ and discarding the outcome leaves precisely

$$
p_+\,\tilde\Pi_{\mathrm{id},++} + p_-\,\tilde\Pi_{\mathrm{id},--} = Ξ_{\mathrm{deph},1}(\tilde{Ϛ}_{\Psi}),
\qquad
p_+ = \frac{2\langle\tilde\Pi_{\mathrm{id},++},\tilde{Ϛ}_{\Psi}\rangle_{*}}{2\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}} = \frac{2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_{\Psi})}{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})} = \tfrac12\left(1 + \vec u\cdot\vec s_{\Psi}\right),
,\qquad 
p_+\,\tilde\Pi_{\mathrm{id},++} + p_-\,\tilde\Pi_{\mathrm{id},--} = Ξ_{\mathrm{deph},1}(\tilde{Ϛ}_{\Psi}),
\qquad
p_- = \frac{2\langle\tilde\Pi_{\mathrm{id},--},\tilde{Ϛ}_{\Psi}\rangle_{*}}{2\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}} = \frac{2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}\tilde{Ϛ}_{\Psi})}{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})} = \tfrac12\left(1 - \vec u\cdot\vec s_{\Psi}\right),
$$

the classical mixture of the two pointer outcomes. The star is inert on $\mathbb{B}_{\Psi}$, and the scalar part of the product is real and non-negative there, so $p_\pm\in[0,1]$. Full dephasing is a non-selective measurement: it records the populations $p_\pm$ and destroys the coherences, but it does not select one of the two outcomes. The output is a mixture, not a pure state.

## From the Bloch Sphere into the Ball

The trajectory picture is now immediate from the Bloch formula. Take a pure state with Bloch vector $\vec s_{\Psi,0}$, $|\vec s_{\Psi,0}| = 1$, and write $s_\parallel = \vec u\cdot\vec s_{\Psi,0}$, $\vec s_\perp = \vec s_{\Psi,0} - s_\parallel\vec u$. Under repeated or continuous dephasing along $\vec u$,

$$
\vec s_{\Psi}(r'_t) = s_\parallel\,\vec u + \exp(-\Gamma r'_t)\,\vec s_\perp .
$$

The path is a straight line, perpendicular to the pointer axis, from the surface point $\vec s_{\Psi,0}$ to the axial point $s_\parallel \vec u$. It begins on the Bloch sphere and enters the ball immediately. The squared radius,

$$
|\vec s_{\Psi}(r'_t)|^2 = s_\parallel^2 + \exp(-2\Gamma r'_t)\,s_\perp^2,
$$

decreases monotonically to $s_\parallel^2$, so by the purity formula the purity $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2) = \tfrac12(1 + |\vec s_{\Psi}|^2)$ decreases monotonically from $1$ toward $\tfrac12(1 + s_\parallel^2)$. Correspondingly the state's deviation from idempotency,

$$
\mathrm{Sc}\left(\tilde{Ϛ}_{\Psi}(r'_t)^2 - \tilde{Ϛ}_{\Psi}(r'_t)\right) = \tfrac14\left(|\vec s_{\Psi}(r'_t)|^2 - 1\right),
$$

descends from $0$ to $\tfrac14(s_\parallel^2 - 1) \leq 0$. The spectrum $\eta_{\pm} = \tfrac12(1 \pm |\vec s_{\Psi}(r'_t)|)$ widens from the pure pair $(1,0)$, and the von Neumann entropy

$$
S(\tilde{Ϛ}_{\Psi}) = -\eta_{+}\log\eta_{+} - \eta_{-}\log\eta_{-},
$$

which is a decreasing function of $|\vec s_{\Psi}|$, increases strictly for any state with $s_\perp \neq 0$.

Two features of this trajectory matter for the projection question. First, the state leaves the sphere unless $s_\perp = 0$, i.e., unless it was already in the pointer basis. A generic pure state becomes mixed, and the idempotent it started as is deformed into a non-idempotent element; the only idempotents that survive full dephasing are the two pointer states $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$, at $s_\parallel = \pm1$. Second, the trajectory has a limit but the limit is reached only asymptotically: for every finite $r'_t$ with $0 < \exp(-\Gamma r'_t) < 1$, the transverse component is nonzero and the state is not in the image of the fully dephasing map. The "projection" onto the pointer axis is the $r'_t \to \infty$ endpoint of a contraction, not an operation performed at any finite time.

At full strength $p=1$, and only then, the contraction is total: the transverse component is annihilated, the image is the pointer diameter, and the map fixes its image pointwise. That is the precise sense in which the end product of complete decoherence is a projection of the Bloch ball onto a diameter. For $0 < p < 1$, the map is an *affine contraction toward that diameter*: its image is a squashed ellipsoid, strictly larger than the diameter, and its fixed-point set is the diameter itself.

## Is Decoherence a Projection?

We can now separate the senses cleanly.

### Sense 1: The input state is a projection

This is the sense in which "idempotent" attaches to the *state*. A pure state is an idempotent element $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$, and decoherence is precisely the process that deforms it into a non-idempotent positive element normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ (scalar part one half). In this sense the title is a statement about what decoherence *acts on*: it acts on an idempotent, and it destroys the idempotency. The deviation scalar $\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi})$ measures how much of the projection structure has been lost.

It is worth being explicit that this is exact and not a metaphor: the condition $\tilde{Ϛ}_{\Psi}^2 = \tilde{Ϛ}_{\Psi}$ is the condition $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2) = 1$, and decoherence makes the purity strictly less than one for every off-axis input.

### Sense 2: Full dephasing is an idempotent channel

At $p = 1$ the channel itself is idempotent, and the projection metaphor becomes exact in a strong operator-algebraic sense. Write $A$ for the complex span of the two pointer idempotents,

$$
A = \left\{ z_+\,\tilde\Pi_{\mathrm{id},++}(\vec u) + z_-\,\tilde\Pi_{\mathrm{id},--}(\vec u) \;:\; z_\pm \in \mathbb{C} \right\},
$$

a two-dimensional commutative ${}^{*}$-subalgebra of $\mathbb{B}$, isomorphic to $\mathbb{C} \oplus \mathbb{C}$ — the algebra of operators diagonal in the pointer basis. Then $Ξ_{\mathrm{deph},1}$ has the following properties, all of them direct consequences of $\tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^2 = \tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0$, and $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = e_t$:

1. **Idempotent:** $(Ξ_{\mathrm{deph},1})^2 = Ξ_{\mathrm{deph},1}$.
2. **Scalar-part preserving:** $2\,\mathrm{Sc}(Ξ_{\mathrm{deph},1}(\tilde{Q})) = 2\,\mathrm{Sc}(\tilde{Q})$.
3. **Unital:** $Ξ_{\mathrm{deph},1}(e_t) = e_t$.
4. **Module property:** $Ξ_{\mathrm{deph},1}(\tilde{Q}_3\tilde{Q}\tilde{Q}_1) = \tilde{Q}_3\,Ξ_{\mathrm{deph},1}(\tilde{Q})\,\tilde{Q}_1$ for all $\tilde{Q}_3, \tilde{Q}_1 \in A$.
5. **Self-adjointness for the Hermitian form:** $2\langle Ξ_{\mathrm{deph},1}(\tilde{Q}),\tilde{Q}_3\rangle_{*} = 2\langle\tilde{Q},\tilde{Q}_3\rangle_{*}$ for all $\tilde{Q}_3 \in A$.

Properties 1–5 are the defining properties of the **conditional expectation that preserves the scalar part** onto $A$. Because the Hermitian form $2\langle\tilde H_\Psi,\tilde{Q}\rangle_{*} = 2(h_t\,Q_t + \vec h_\Psi\cdot\vec Q)$ is positive definite on $\mathbb{B}_{\Psi}$, property 5 says that, restricted to Hermitian elements, $Ξ_{\mathrm{deph},1}$ is exactly the **orthogonal projection** of $\mathbb{B}_{\Psi}$ onto the Hermitian part of $A$, namely $\mathrm{span}_{\mathbb{R}}\{e_t, i\vec u\}$: it is the closest pointer-diagonal operator to $\tilde{Q}$ in the Hilbert–Schmidt geometry. Equivalently, in the pointer basis,

$$
Ξ_{\mathrm{deph},1}(\tilde{Ϛ}_{\Psi}) = 2\,\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id},++}(\vec u)\,\tilde{Ϛ}_{\Psi}\right)\tilde\Pi_{\mathrm{id},++}(\vec u) + 2\,\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id},--}(\vec u)\,\tilde{Ϛ}_{\Psi}\right)\tilde\Pi_{\mathrm{id},--}(\vec u),
$$

the diagonal part of $\tilde{Ϛ}_{\Psi}$ in that basis. This is the strongest sense in which "idempotent projection" is a correct description: full dephasing *is* a projection, in the exact sense of a conditional expectation that preserves the scalar part, and its image is the set of states diagonal in the pointer basis.

### Sense 3: Partial dephasing is a contraction, not a projection

For $0 < p < 1$, none of the above survives as a characterization of a projection. The map is not idempotent. Its fixed points are the pointer diameter, but its image is strictly larger than that diameter: it is a strict contraction of the Bloch ball toward the pointer diameter, with the transverse component merely damped rather than annihilated.

There is a further, sharper way to see that it is not a projection, which also locates the irreversibility precisely. As a linear map on the Bloch vector, the transverse eigenvalue of $Ξ_{\mathrm{deph},p}$ is $1-p \neq 0$, so $Ξ_{\mathrm{deph},p}$ is **mathematically invertible** for every $p < 1$; its inverse simply scales the transverse components back up by $1/(1-p)$. But that inverse is **not a channel**: scaling transverse components *up* by more than one maps some states outside the Bloch ball, so the inverse is not positive, hence not completely positive. Dephasing for $0<p<1$ is therefore invertible as a linear map and irreversible as a physical process. Irreversibility here is not the same as mathematical non-invertibility; it is the failure of the inverse to be a valid quantum operation. Only at $p=1$ does the map become mathematically non-invertible — rank-deficient in the transverse direction — and it is exactly there that it also becomes a projection. The projection metaphor and true irreversibility arrive together, at full dephasing.

Two further caveats complete the honest accounting.

First, the non-selective character. Full dephasing is a *measurement without selection*: it produces the mixture $p_+\tilde\Pi_{\mathrm{id},++} + p_-\tilde\Pi_{\mathrm{id},--}$ and does not choose between the outcomes. It is a projection in the operator-algebraic sense, not a collapse onto a single idempotent. The selective update $\tilde{Ϛ}_{\Psi} \mapsto \tilde\Pi_{\mathrm{id},++}$, discussed in *Quantum Physics in Biquaternionic Form*, is a different operation; decoherence as such does not perform it.

Second, idempotency alone does not single out dephasing. The completely depolarizing map at full strength, $\tilde{Ϛ}_{\Psi} \mapsto \tfrac12 e_t$, is also idempotent and preserves the scalar part, and it is a conditional expectation onto the scalars. In general, a trace-preserving idempotent channel on a qubit is a conditional expectation onto a ${}^{*}$-subalgebra of $\mathbb{B}$ (its Hermitian part lying in $\mathbb{B}_{\Psi}$), and the nontrivial possibilities are the pointer subalgebras $A = \mathbb{C}\tilde\Pi_{\mathrm{id},++} \oplus \mathbb{C}\tilde\Pi_{\mathrm{id},--}$ (dephasing in some basis) and the scalars $\mathbb{C}e_t$ (full depolarization), together with the identity. So "idempotent projection" is a class, not a synonym for decoherence; what distinguishes dephasing within that class is that its fixed algebra is non-central, i.e., it selects a basis rather than erasing all directions alike.

## Pointer Basis and Einselection

The dephasing channel is specified by a single unit vector $\vec u$, and everything in the preceding section — the pointer subalgebra, the fixed set, the surviving idempotents — is organized around the basis it defines. This is the framework's rendering of the **pointer basis** and **einselection**, and it is worth stating exactly how far it goes.

The algebra supports the following statements once $\vec u$ is fixed.

- **The pointer basis is a commutative subalgebra.** The two idempotents $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$ commute and generate $A \cong \mathbb{C}\oplus\mathbb{C}$. These are the minimal projections of $A$, and they are the only pure states fixed by the channel: the states on the pointer diameter that are pure are exactly $\vec s_{\Psi} = \pm\vec u$.
- **The pointer states are the robust states.** Under $Ξ_{\mathrm{deph},p}$, the fixed states for every $p \in (0,1]$ are exactly the pointer-diagonal states $s_\perp = 0$; the populations of the pointer idempotents are invariants, $p_+=\langle\tilde\Pi_{\mathrm{id},++},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_{\Psi}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi}),\quad p_-=\langle\tilde\Pi_{\mathrm{id},--},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}\tilde{Ϛ}_{\Psi}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, whose numerator is $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_{\Psi}^{*}),\quad 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}\tilde{Ϛ}_{\Psi}^{*})$, while the coherences between them decay. The pointer states are the states whose measurement statistics are unaffected by the channel; superpositions are not.
- **The channel is invariant under the pointer phase rotation.** $Ξ_{\mathrm{deph},p}$ commutes with conjugation by $\exp(-i\theta_{\mathrm{cen}}\alpha)$ with $\theta_{\mathrm{cen}}$ real, $\alpha = i\vec u$, the one-parameter group of unitaries that fixes $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$. The symmetry group of the pointer basis is the $\mathrm{U}(1)$ generated by the pointer observable $\alpha = i\vec u$; the pointer idempotents are precisely the pure states invariant under it.

What the algebra does **not** supply is which $\vec u$ is selected. The direction is an input to the dephasing channel, not an output of it. In the physical account of einselection, $\vec u$ is determined by the system–environment interaction: the environment couples to a particular observable, and the pointer basis is the eigenbasis of that observable, the basis in which the interaction is diagonal. The biquaternion framework represents the *consequence* of that coupling — the channel $Ξ_{\mathrm{deph},p}$ and the subalgebra $A$ — but it contains no dynamics of system–environment coupling from which $\vec u$ could be derived. The framework therefore supports the *structure* of einselection (a preferred commutative subalgebra, stable idempotents, decaying coherences) without deriving the *selection* (why that subalgebra). That limitation is intrinsic to the operational interpretation, in which the channel is the data and the environment is not described.

## The Measurement Problem as an Element Count

**The reformulation, in one paragraph.** Fix a state $\tilde\varrho_\Psi$ and a pointer axis $\vec u$. Two conditions are imposed on the post-measurement element: **(i)** it is diagonal in the pointer basis — it carries no coherence between $\tilde\Pi_{\mathrm{id},++}(\vec u)$ and $\tilde\Pi_{\mathrm{id},--}(\vec u)$; **(ii)** it has the correct weights $p_\pm=\tfrac12(1\pm\vec u\cdot\vec s_\Psi)$. The element satisfying both is

$$
\tilde\varrho_{\Psi,d}=\tfrac12\left(1+\vec u\cdot\vec s_\Psi\right)\tilde\Pi_{\mathrm{id},++}(\vec u)+\tfrac12\left(1-\vec u\cdot\vec s_\Psi\right)\tilde\Pi_{\mathrm{id},--}(\vec u),
$$

**and it is the unique one.**

**The geometry that settles it.** The states diagonal in the pointer basis are exactly the points of the **diameter** of the Bloch ball along $\vec u$; the two outcomes are its **endpoints**. The weights place the element at the parameter $\tfrac12(1+\vec u\cdot\vec s_\Psi)$ along that diameter. Whenever $0<|\vec u\cdot\vec s_\Psi|<1$ the parameter is strictly between $0$ and $1$, so **conditions (i) and (ii) determine an interior point and exclude both endpoints.** They determine the segment, never the endpoint.

**The one case where the difference disappears.** At $|\vec u\cdot\vec s_\Psi|=1$ — a pure state aligned with the pointer axis — the mixture **is** an endpoint. That is the case of every textbook collapse example: the state measured is an eigenstate of the measured observable, so the "collapse" moves the state nowhere, and the selection step is invisible because it agrees with the statistics. **The collapse postulate looks harmless precisely where it is vacuous**, and every informative measurement is off-axis, where the two conditions disagree with any single outcome.

**What the algebra does and does not contain.** It contains the reversible evolution $\tilde\varrho\mapsto\tilde r\tilde\varrho\tilde r^{*}$; the two conditional updates $\tilde\varrho\mapsto p_+\tilde\Pi_{\mathrm{id},++},\quad \tilde\varrho\mapsto p_-\tilde\Pi_{\mathrm{id},--}$, normalised to the idempotent itself; and their statistical average, which is $\tilde\varrho_{\Psi,d}$ above. It contains **no element and no operation carrying the index $\pm$**: no element selects $\tilde\Pi_{\mathrm{id},++}$ over $\tilde\Pi_{\mathrm{id},--}$, and none selects the $*$-unitary branch over the idempotent branch. **The state determines the numbers but not which outcome**, and that sentence, translated into the algebra, is "the outcome index is not an algebraic coordinate".

**What the reformulation changes.** It does not solve the problem; it **relocates** it. The question stops being "when does a superposition collapse" — a question about a process the algebra never contains — and becomes **"does any element carry the outcome index"**, a question about a set, whose answer is a clean and checkable no. That is the honest exchange: **a postulate removed from the axioms and replaced by a definite negative statement about the algebra.** Nothing predictive is lost, because no prediction ever used the index: the Born weights, the dephasing channel and every cross section are functions of $\tilde\varrho_\Psi$ alone.

**And the residue, stated plainly.** A negative statement is not an explanation of why one outcome occurs. The framework says the index is not there; it does not say what puts it there. That residue is the measurement problem, neither sharpened nor dissolved — and the value of the algebraic form is that the residue is now **one sentence with a definite subject**, not a fog around the word "collapse".

## Relation to the Quantum–Classical Divide

The companion article *The Quantum–Classical Divide in the Biquaternion Framework* expresses the operational criterion of Korolkova, Sánchez-Soto, and Leuchs in the language of this series: quantum non-separability is signalled by **two idempotents** acting on the two partitions (two projective measurements), classical non-separability by **one idempotent and one $*$-unitary** (one measurement, one filter). The article closes by asking whether the *number of available idempotents* can itself be a dynamical variable — whether a configuration can lose an idempotent measurement channel through decoherence.

The dephasing channel answers that question in a precise and limited way. Two observations.

First, full dephasing *is* the operation the classical side of the criterion uses. At $p=1$, $Ξ_{\mathrm{deph},1}$ is a non-selective idempotent operation on the partition: it is a projective measurement followed by discarding the outcome. An idempotent acting on one partition, with a $*$-unitary filter on the other, is exactly the classical pattern $\tilde Q_A \otimes \tilde\Pi_{\mathrm{id},B}$ of the divide article. So the fully decohered partition has, operationally, the classical profile: its only idempotent measurements are the commuting pointer ones, and its remaining structure is a classical probability distribution over them.

Second, partial dephasing explains how a partition gets there. For $0<p<1$, the coherence that the quantum case requires — the transverse Bloch components, which make two non-commuting measurements jointly informative — is damped but not erased. The map is a contraction toward the pointer diameter, and for every $0<p\le1$ the only pure states in its image are the two pointer idempotents; in the coarse-grained description, therefore, the idempotents surviving on a decohered partition are $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$, which commute and span only a commutative subalgebra, so no two *incompatible* idempotents remain and the partition's state space has become a classical simplex. In this operational sense the count of usable idempotents is indeed dynamical, as the divide article conjectured.

Two qualifications keep this honest. First, decoherence does not remove the idempotents from the algebra; it removes the *coherences between them* from the state. The non-commuting idempotents still exist mathematically; what fails is that a decohered state cannot support the kind of joint-measurement structure the quantum case needs. Second, the divide article's structural refinement — that quantum non-separability lives in a *fundamental* element of $\mathbb{B}_{\Psi}^{\otimes n}$ while classical non-separability lives in a *derived* coherence matrix — is echoed here but with a caveat. Decoherence makes the reduced/system state a classical probability distribution over pointer idempotents, which has the profile of a derived element. But by Stinespring dilation the full system-plus-environment state remains a fundamental state of a larger algebra; the classicality is a feature of the discarded description, not of the world. The framework can express that, but it does not supply the environment that would make it a physical statement rather than a formal one.

## Collective Dephasing and the Decoherence-Free Singlet

A source in the literature closes with the claim that a maximally entangled system "remains immune to decoherence" (Obojska, *Journal of Physics Communications* **4** (2020) 055018). The claim is half right. The half that is right is a standard fact that the channel picture of this article states exactly, and the distinction that makes it half right is the distinction between **collective** and **local** noise.

The singlet module vector $v_{\Xi_-}=(e_{01}-e_{10})/\sqrt2$, with idempotent $\widetilde\Pi_{\mathrm{id,sing}}=v_{\Xi_-}v_{\Xi_-}^{*}$ and product module basis vectors $e_{01},e_{10}$, is the standard example of a **decoherence-free subspace**. Take the dephasing of the preceding sections, but couple it to the *total* spin rather than to one qubit: the noise generator is

$$
\alpha\otimes e_t+e_t\otimes\alpha,\qquad \alpha=i\vec u,
$$

the same pointer observable applied to both qubits. Then the generator annihilates the singlet,

$$
\boxed{\;\bigl(\alpha\otimes e_t+e_t\otimes\alpha\bigr)v_{\Xi_-}=0\;} ,
$$

so the singlet module vector is annihilated by the collective generator and the singlet idempotent is invariant under the collective dephasing for every strength. In the language of the pointer basis, the singlet lies entirely in the fixed set of the collective channel: it is a fixed state of that channel. This is the sense in which the source's claim is correct.

Independent local noise is different. Coupling the dephasing to one qubit only, with generator $\alpha\otimes e_t$, does not annihilate the singlet:

$$
(\alpha\otimes e_t)v_{\Xi_-}\neq0 ,
$$

so the local generator does not annihilate the singlet. At full strength the local channel replaces the singlet by the separable mixture

$$
\tfrac{1}{2}\tilde Q_{\mathrm{id},01}+\tfrac{1}{2}\tilde Q_{\mathrm{id},10} ,
$$

the classical mixture of the two anti-aligned product states, of vanishing concurrence. So the singlet is not immune to local dephasing; no maximally entangled state is. The correct statement of the source's claim is: **a maximally entangled state can be immune to the part of the noise that acts collectively on the two subsystems, and the singlet is the canonical case; it is not immune to independent local noise.**

Two remarks keep this in the framework's register. First, the two channels are the same dephasing map of the preceding sections, applied to the two-qubit algebra $\mathbb{B}\otimes\mathbb{B}$; what differs is the observable that is dephased — the total spin versus a single spin — and not the form of the map. Second, the immunity is a property of the *state*, not of the algebra: the collective fixed set is what it is whether or not the singlet occupies it. This is the many-qubit question that the single-qubit treatment of this article does not develop. The tensor-product structure is inherited, as the closing section notes, and the decoherence-free subspace is the first place where that inherited structure does physical work.

## What the Framework Does and Does Not Explain

**What it does explain, or make exact.**

- **The algebraic meaning of coherence and its loss.** Coherences are the transverse Bloch components, equivalently the off-diagonal entries in the pointer basis, equivalently the expectation values of the scalar-free observables orthogonal to $\vec u$. Dephasing scales them by $1-p$ and preserves the populations. This is exact and derivable from the algebra.
- **Purity as idempotency, and decoherence as a deformation.** The identity $\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi} = \tfrac14(|\vec s_{\Psi}|^2-1)e_t$ turns "loss of coherence" into a single scalar whose vanishing is purity. Decoherence is literally the deformation of an idempotent into a non-idempotent positive normalised element (scalar part one half).
- **The sense of the projection metaphor.** Full dephasing is a conditional expectation that preserves the scalar part onto the pointer subalgebra, hence an orthogonal projection with respect to the plain form, hence an idempotent channel. This is where the title's phrase is exactly true.
- **The failure of the projection metaphor.** For $0<p<1$ the channel is not idempotent; dephasing twice is dephasing harder. It is a contraction of the Bloch ball toward the pointer diameter, and although mathematically invertible, its inverse is not completely positive, so it is physically irreversible. This is where the title's phrase, read as a description of the generic process, is false.
- **The pointer basis and einselection structure.** Once the pointer observable is fixed, the pointer idempotents, the commutative pointer subalgebra, its $\mathrm{U}(1)$ symmetry, the fixed set, and the stable populations are all algebraically explicit.
- **The relation to the reversible/irreversible dichotomy.** Dephasing is a Kraus-rank-two channel for every $0 < p \leq 1$ (rank one only at $p=0$, where it is the identity), hence irreversible; the reversible channels are exactly the unitarily-conjugate, Kraus-rank-one maps. Irreversibility is a property of the channel's algebraic form, not an extra postulate.

**What it does not explain.**

- **Which pointer basis.** The direction $\vec u$ is an input. The framework does not derive it, because it does not describe the system–environment interaction that selects it. Einselection's *dynamics* is outside the algebra. An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), reads the axis as the medium's local mode structure and proposes that a record is an excitation this channel leaves fixed and that has no lower level carrying its quantum numbers; the reading supplies a provenance and no mechanism, and the axis remains an input.
- **The environment and the rate.** The decay parameter $p$, or the rate $\Gamma$, is a free input; the environment of the Stinespring dilation is formal. The framework provides no equation of motion for $\Gamma$, no coupling constants, no environmental spectral density.
- **The selection of an outcome.** Full dephasing is non-selective: it produces a classical mixture of the pointer outcomes and does not choose one. Decoherence by itself does not solve the measurement problem, and the framework does not claim that it does. The selection problem is untouched.
- **Why irreversibility is physical rather than merely mathematical.** That the dephasing inverse is not completely positive is a theorem; why the world's dynamics should be so structured, or why environments begin effectively unentangled, is not addressed.
- **Empirical content.** As with the rest of the operational framework, the dephasing channel in biquaternion notation is standard open-systems theory transcribed; it predicts nothing that the standard theory does not.
- **Extension.** The treatment is single-qubit. Many-qubit decoherence, entanglement between decohered qubits, and the field-theoretic setting are not developed here, and the tensor-product structure of the framework — the analogue of the reduction over one factor that Stinespring dilation requires — is inherited rather than derived.

## Situation in Case of a Chosen Axis

**This section is conditional.** One axis is chosen for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis of the environment's preferred basis, and the projection read is the pointer value.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

A pure state of the informational sector is an idempotent element of $\mathbb{B}_{\Psi}$: $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$. Its mixedness is measured by the deviation $\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi} = \tfrac14(|\vec s_{\Psi}|^2-1)e_t$, whose vanishing is exactly purity. Decoherence, in the form of the dephasing channel of the companion article, deforms an idempotent into a non-idempotent positive normalised element (scalar part one half): it preserves the populations and scales the coherences by $1-p$, sending the Bloch vector $\vec s_{\Psi} \mapsto (1-p)\vec s_{\Psi} + p(\vec u\cdot\vec s_{\Psi})\vec u$ and carrying a pure state from the Bloch sphere into the ball along a straight line toward the pointer axis.

The title's phrase "idempotent projection" must therefore be read with care, and the distinction between an idempotent *element* and an idempotent *channel* is the spine of the subject:

- The **input state** is an idempotent; decoherence destroys that idempotency.
- **Full dephasing** ($p=1$) is an idempotent channel: a conditional expectation that preserves the scalar part onto the pointer subalgebra, i.e., an orthogonal projection with respect to the plain form, whose image is the pointer diameter and whose Kraus rank is two.
- **Partial dephasing** ($0<p<1$) is not idempotent: $Ξ_{\mathrm{deph},p} \circ Ξ_{\mathrm{deph},p} = Ξ_{\mathrm{deph},2p-p^2} \neq Ξ_{\mathrm{deph},p}$. It is a contraction, not a projection; it is mathematically invertible but physically irreversible, because its inverse is not completely positive.

The pointer basis is the commutative ${}^{*}$-subalgebra of $\mathbb{B}$ generated by the two idempotents along $\vec u$ (its Hermitian part lies in $\mathbb{B}_{\Psi}$); its idempotents are the only pure states fixed by the channel, and the subalgebra is invariant under the $\mathrm{U}(1)$ phase rotation they generate. The framework supplies this structure once $\vec u$ is given, but it does not derive $\vec u$, the environment, the rate, or the selection of an outcome. In the language of the quantum–classical divide, decoherence is the process by which a partition loses its incompatible idempotents — becoming, operationally, a classical simplex over the pointer states — while the underlying system-plus-environment state remains fundamental. That is what the algebra explains; what lies beyond it is the dynamics that the algebra does not contain.

One many-qubit case belongs here because a source overstates it. The singlet module vector $v_{\Xi_-}$ gives the **decoherence-free** state $\widetilde\Pi_{\mathrm{id,sing}}$ for the part of the noise that acts collectively on the two qubits: the collective generator $\alpha\otimes e_t+e_t\otimes\alpha$ annihilates it, and it is fixed by the collective channel at every strength. It is not, however, immune to independent local dephasing, which drives it to the separable mixture $\tfrac12\tilde Q_{\mathrm{id},01}+\tfrac12\tilde Q_{\mathrm{id},10}$. The immunity is a property of one state under one channel, not of entanglement as such.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (states and observables) |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (generators of reversible evolution) |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$ | State with Bloch vector $\vec s_{\Psi}$, $\lvert\vec s_{\Psi}\rvert\leq1$ |
| $\tilde\Pi_{\mathrm{id},++}(\vec u) = \tfrac12(e_t + i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u) = \tfrac12(e_t - i\vec u)$ | Pointer idempotents (pure states along $\vec u$) |
| $2\,\mathrm{Sc}(\tilde Q)$ | Twice the scalar part, the number the old trace symbol carried |
| $2\langle\tilde Q_{\mathrm{id}},\tilde{Ϛ}_{\Psi}\rangle_{*} = 2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde{Ϛ}_{\Psi})$ | Born weight of $\tilde Q_{\mathrm{id}}$ in the state $\tilde{Ϛ}_{\Psi}$ |
| $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2) = \tfrac12(1 + \lvert\vec s_{\Psi}\rvert^2)$ | Purity |
| $\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi} = \tfrac14(\lvert\vec s_{\Psi}\rvert^2-1)e_t$ | Deviation from idempotency (mixedness) |
| $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural} = \tfrac14(1-\lvert\vec s_{\Psi}\rvert^2)e_t$ | Biquaternion norm (positivity condition) |
| $Ξ_{\mathrm{deph},p}$ | Dephasing channel of strength $p \in [0,1]$ along $\vec u$ |
| $Ξ_{\mathrm{deph},p}(\tilde{Ϛ}_{\Psi}) = (1-p)\tilde{Ϛ}_{\Psi} + p(\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},--})$ | Dephasing action on states |
| $\tilde M_{\mathrm{kraus},0} = \sqrt{1-p}\,e_t,\ \tilde M_{\mathrm{kraus},1,2} = \sqrt{p}\,\tilde\Pi_{\mathrm{id},++},\quad \tilde M_{\mathrm{kraus},0} = \sqrt{1-p}\,e_t,\ \tilde M_{\mathrm{kraus},1,2} = \sqrt{p}\,\tilde\Pi_{\mathrm{id},--}$ | Kraus operators of dephasing |
| $\vec s_{\Psi} \mapsto (1-p)\vec s_{\Psi} + p(\vec u\cdot\vec s_{\Psi})\vec u$ | Dephasing action on the Bloch vector |
| $Ξ_{\mathrm{deph},p} \circ Ξ_{\mathrm{deph},q} = Ξ_{\mathrm{deph},p+q-pq}$ | Composition law |
| $\alpha = i\vec u$, $\alpha^2 = e_t$ | Pointer observable |
| $\alpha\otimes e_t+e_t\otimes\alpha$ | Collective dephasing generator (total spin) |
| $v_{\Xi_-}=\tfrac{1}{\sqrt2}(e_{01}-e_{10})$, $\widetilde\Pi_{\mathrm{id,sing}}=v_{\Xi_-}v_{\Xi_-}^{*}$ | Singlet module vector and idempotent; decoherence-free for collective dephasing |
| $A = \mathbb{C}\tilde\Pi_{\mathrm{id},++} \oplus \mathbb{C}\tilde\Pi_{\mathrm{id},--}$ | Pointer (commutative) subalgebra |
| $S(\tilde{Ϛ}_{\Psi}) = -\eta_{+}\log\eta_{+} - \eta_{-}\log\eta_{-}$ | Von Neumann entropy, $\eta_{\pm} = \tfrac12(1\pm\lvert\vec s_{\Psi}\rvert)$ |
| $Ξ(\tilde{Ϛ}_{\Psi}) = \sum_l \tilde M_{\mathrm{kraus},l}\tilde{Ϛ}_{\Psi}\tilde M_{\mathrm{kraus},l}^{*}$ | Kraus representation of a channel |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for quantum channels, the Kraus representation, and the dephasing and depolarizing channels.
- K. Kraus, *States, Effects, and Operations* (Springer, 1983), for completely positive maps and the conditional-expectation structure of idempotent operations.
- W. H. Zurek, "Pointer basis of quantum apparatus: Into what mixture does the wave packet collapse?" *Physical Review D* **24** (1981) 1516, and "Decoherence, einselection, and the quantum origins of the classical," *Reviews of Modern Physics* **75** (2003) 715, for pointer bases and einselection.
- E. Joos and H. D. Zeh, "The emergence of classical properties through interaction with the environment," *Zeitschrift für Physik B* **59** (1985) 223, for the original decoherence mechanism.
- A. Peres, *Quantum Theory: Concepts and Methods* (Kluwer, 1995), for non-selective measurements, mixing, and the Bloch-ball geometry.
- G. Lindblad, "On the generators of quantum dynamical semigroups," *Communications in Mathematical Physics* **48** (1976) 119–130, for the semigroup form of continuous decoherence.
- D. Petz, *Quantum Information Theory and Quantum Statistics* (Springer, 2008), for conditional expectations that preserve a trace and the fixed-point theory of completely positive maps.
- N. Korolkova, L. Sánchez-Soto, and G. Leuchs, "An operational distinction between quantum entanglement and classical non-separability," arXiv:2405.15692 (2024), for the operational criterion discussed in the companion article on the quantum–classical divide.
- Lidia Obojska, "Patterns of maximally entangled states within the algebra of biquaternions," *Journal of Physics Communications* **4** (2020) 055018, for the claim that a maximally entangled state is immune to decoherence, corrected in *Collective Dephasing and the Decoherence-Free Singlet*.
- The companion articles of this series: [Quantum Physics in Biquaternionic Form](states-observables-and-the-born-weight.html), [Quantum Channels and the Reversible/Irreversible Dichotomy](quantum-channels-and-the-reversible-irreversible-dichotomy.html), [The Quantum–Classical Divide in the Biquaternion Framework](the-quantum-classical-divide-in-the-biquaternion-framework.html), and [States, Observables and the Born Weight](states-observables-and-the-born-weight.html).
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](../articles_maths/biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the pointer idempotents read as the fixed half of a record criterion, and the axis read as the medium's local mode structure.
