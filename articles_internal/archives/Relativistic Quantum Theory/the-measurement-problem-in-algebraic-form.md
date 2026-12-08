# __The Measurement Problem in Algebraic Form__

----> <a href="the-measurement-problem-in-algebraic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The measurement problem is the unresolved question of how the definite, single outcomes of measurement are related to a formalism whose states evolve deterministically and linearly. It has been argued for a century, and it is not settled. The biquaternion framework of the companion articles is a **reformulation of standard quantum physics**: it reproduces the standard predictions, introduces no new empirical content, and therefore cannot settle an interpretive or empirical dispute that standard quantum physics does not settle. This article proposes no solution.

What it does is narrower, and worth doing carefully. A reformulation changes which notions are primitive, and the measurement problem is stated in terms of primitive notions. The question here is: **stated in the objects of the framework, what is the measurement problem, and what does the restatement change?**

The answer, in advance, is one change in form and no change in physics. In its usual statement the problem is a clash between **two kinds of time evolution** — a $*$-unitary evolution and a projection — with no rule saying when each applies. In the framework both are instances of the **same bilinear operation**, $\tilde{Q} \mapsto \tilde{Q}_3 \tilde{Q} \tilde{Q}_3^{*}$ (with renormalization in the measurement case), applied with an acting element $\tilde{Q}_3 \in \mathbb{B}$ of one of two algebraic types: **$*$-unitary** ($\tilde{Q}_3\tilde{Q}_3^{*} = e_t$) or **Hermitian idempotent** ($\tilde{Q}_3^2 = \tilde{Q}_3 = \tilde{Q}_3^{*}$). The two kinds of time evolution are thus one operation form applied to two classes of element. That is an exact restatement, and it moves the centre of gravity of the problem — from a boundary between physical regimes to a choice of acting element — without supplying a rule for the choice.

The residue is stated below as the algebraic form of the problem. The companion article *Decoherence as Idempotent Projection* is then used to say exactly what the framework's dephasing model of decoherence does in this language: it supplies a unique channel that removes the coherences while preserving the outcome statistics, and that channel's output is the **average** of the outcomes, not one of them. The difference between the mixture and the outcome is thereby a difference between a segment of the Bloch ball and an endpoint of that segment. What the framework cannot do is make the endpoint a function of the state. That failure is the selection problem in algebraic form, and no change of notation removes it.

The article proceeds as follows: the problem in standard terms; the algebraic vocabulary of acting elements; the problem stated in algebraic form; what decoherence supplies; the selection step; the preferred basis and the cut; what the restatement changes, and what it does not.

The conventions are those of the companion articles. The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; $\mathbb{B}_{\Psi}$ is the Hermitian subspace of states and observables, $\mathbb{B}_{\Phi}$ the anti-Hermitian subspace of generators, and $\mathbb{B}_{H}$ the real-quaternion subspace. The quaternion units are $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$, and $i$ is the central scalar imaginary. The plain form is $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ with $\langle e_t\rangle=1$; the matrix trace of an element, where one is quoted, is the matrix-representation reading of twice its scalar parts scalar part, $\operatorname{tr}\mathsf M_2(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)=2\langle\tilde Q,e_t\rangle$, and the Born weight is $2\langle\tilde\Pi_{\mathrm{id}},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi^{*})$.

## The Problem in Standard Terms

It is worth separating the strands that the single phrase "the measurement problem" runs together, because the framework bears on them unequally. In the standard formulation:

1. **Two evolutions.** The theory has a $*$-unitary evolution for isolated systems and a projective update for measurement, with no rule fixing when each applies. This is the "when does the projection happen" or "cut" question.
2. **The preferred basis.** A $*$-unitary interaction of a system with an apparatus generically entangles them; the formalism does not by itself say in which basis the apparatus registers a definite value.
3. **The selection of an outcome.** After decoherence, the reduced state is a mixture. A mixture is not a single outcome: it does not say which value was realised, and the formalism does not supply the missing fact. This is sometimes called the "and/or" problem.
4. **The probabilities.** The Born rule assigns numbers to outcomes; why those numbers are frequencies, and why there is probability at all in a deterministic theory, is a further question.
5. **The regress.** Attempting to place the cut inside the physical world — treating the apparatus, or the observer, as another quantum system — shifts the question to the enlarged system rather than answering it. This is the von Neumann chain.

These strands are not independent, but they are distinct, and a reformulation can bear on one and not another. The remainder of the article states each in the framework's terms and says, for each, what the restatement does and does not change.

## The Algebraic Vocabulary

Recall from *Quantum Physics in Biquaternionic Form* that a state of the informational sector is an element

$$
\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}\left(e_t + i\,\vec s_{\Psi}\right), \qquad \vec s_{\Psi} \in \mathbb{R}^3, \quad |\vec s_{\Psi}| \leq 1,
$$

that a general observable is a Hermitian element

$$
\tilde H_\Psi = h_t\, e_t + i\,\vec h_\Psi, \qquad \vec h_\Psi \in \mathbb{R}^3,
$$

and that a pure state is an idempotent

$$
\tilde\Pi_{\mathrm{id},1,2}(\vec u) = \tfrac{1}{2}\left(e_t \pm i\,\vec u\right), \qquad \vec u \text{ a unit pure real quaternion},
$$

with $\tilde\Pi_{\mathrm{id},1,2}^2 = \tilde\Pi_{\mathrm{id},1,2}$, $\tilde\Pi_{\mathrm{id},1,2}^{*} = \tilde\Pi_{\mathrm{id},1,2}$, $\langle\tilde\Pi_{\mathrm{id},1,2},e_t\rangle_{*}=\tfrac12$ (scalar part one half), $\tilde\Pi_{\mathrm{id},1} + \tilde\Pi_{\mathrm{id},2} = e_t$, and $\tilde\Pi_{\mathrm{id},1}\tilde\Pi_{\mathrm{id},2} = 0$. The Born rule is the normalised Hermitian form $\langle\tilde\Pi_{\mathrm{id},1,2},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}$; in the $2\times2$ image it is the pairing formula

$$
p_\pm = \frac{2\langle\tilde\Pi_{\mathrm{id},1,2}(\vec u_\Psi),\tilde{Ϛ}_{\Psi}\rangle_{*}}{2\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}} = \frac{2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},1,2}(\vec u_\Psi)\tilde{Ϛ}_{\Psi})}{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})} = \tfrac{1}{2}\left(1 \pm \vec u_\Psi\cdot\vec s_{\Psi}\right),
$$

where $\vec u_\Psi = \vec h_\Psi/|\vec h_\Psi|$ is the measurement direction. The star is inert on $\mathbb{B}_{\Psi}$, and the scalar part of the product is real and non-negative there, so $p_\pm\in[0,1]$.

**Normal is the precondition.** The vocabulary above uses Hermitian observables, and a Hermitian element is normal, $\tilde H_\Psi\tilde H_\Psi^{*}=\tilde H_\Psi^{*}\tilde H_\Psi$. For an element with distinct eigenvalues, normality is exactly what makes the eigenprojections Hermitian, so that the two outcomes are orthogonal projectors of the sector. Otherwise $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$ still holds, but the eigenprojections are not Hermitian (*The Biquaternion Eigenvalue Decomposition*, §*The Hermitian Case*). For a non-normal element the left and right eigenbases differ, the eigenvalues need not be real, and the Born formula above is not available. The measurement problem is therefore posed here for normal observables. A non-normal reading needs a biorthogonal probability calculus, and the framework supplies one: *Biorthogonal Quantum Mechanics and the Biquaternion Spectrum* gives the left and right eigenbases, the biorthogonal weights and the density matrix as the normal contrast class. The measurement problem as posed here remains the normal case.

### One Operation Form, Two Kinds of Element

The central algebraic observation for the present subject is this. For any $\tilde{Q}_3 \in \mathbb{B}$ define the **conjugation**

$$
\Gamma_{\tilde{Q}_3}: \tilde{Q} \;\longmapsto\; \tilde{Q}_3\,\tilde{Q}\,\tilde{Q}_3^{*} .
$$

The framework's two fundamental operations are both instances of $\Gamma_{\tilde{Q}_3}$, distinguished only by an algebraic property of $\tilde{Q}_3$:

- **$*$-Unitary element.** If $\tilde Q_3\tilde Q_3^{*} = e_t$, then $\Gamma_{\tilde Q_3}(\tilde{Ϛ}_{\Psi}) = \tilde Q_3\tilde{Ϛ}_{\Psi}\tilde Q_3^{*}$ is the reversible evolution of the state (equivalently, of any observable in the Heisenberg picture). It preserves the plain form, hence the Born probabilities, and it preserves the biquaternion norm; it is an algebra automorphism. It is generated by a Hermitian element: $\tilde Q_3(r'_t) = \exp(-i\theta_{\mathrm{evo}})$.
- **Idempotent element.** If $\tilde{Q}_3 = \tilde\Pi_{\mathrm{id},1,2}(\vec u_\Psi)$, then, since $\tilde\Pi_{\mathrm{id},1,2}^{*} = \tilde\Pi_{\mathrm{id},1,2}$, the conjugation is the **two-sided operator**

$$
\Gamma_{\tilde\Pi_{\mathrm{id},1,2}}(\tilde{Ϛ}_{\Psi}) = \tilde\Pi_{\mathrm{id},1,2}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},1,2} = p_\pm \tilde\Pi_{\mathrm{id},1,2},
$$

using $\tilde\Pi_{\mathrm{id},1,2}^2 = \tilde\Pi_{\mathrm{id},1,2}$ and $\langle\tilde\Pi_{\mathrm{id},1,2},\tilde{Ϛ}_{\Psi}\rangle_{*} = \tfrac12 p_\pm$. As a linear map on the four-dimensional real space $\mathbb{B}_{\Psi}$, this has rank one: its image is the single ray spanned by $\tilde\Pi_{\mathrm{id},1,2}$. It does not preserve the biquaternion norm unless $\tilde\Pi_{\mathrm{id},1,2} = e_t$, and it is not invertible.

The angle is $\theta_{\mathrm{evo}}$, the scalar part of $\tilde H_\Psi$ times the interval over $\frac{1}{2\pi}\,c$: the generator is anti-Hermitian, so its scalar part is purely imaginary and the angle is real.

The measurement update of *Quantum Physics in Biquaternionic Form* is the normalized version of the idempotent case,

$$
\tilde{Ϛ}_{\Psi} \;\longmapsto\; \frac{\tilde\Pi_{\mathrm{id},1,2}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},1,2}}{2\langle\tilde\Pi_{\mathrm{id},1,2},\tilde{Ϛ}_{\Psi}\rangle_{*}} = \tilde\Pi_{\mathrm{id},1,2} ,
$$

and the reversible evolution is the $*$-unitary case. So the reversible/irreversible dichotomy, which the standard formalism states as a distinction between two postulated dynamics, is here a distinction between two classes of element of one algebra, acting through one operation form.

This restatement is exact. It is also only a restatement: membership in one class or the other is a property of an element, and an element does not act unless something selects it. The selection of the element is what the algebra does not supply, and that is the subject of the next section.

### The Polar Form of the Acting Element

The acting element $\tilde Q_3$ is the Kraus operator of the outcome, and $\Gamma_{\tilde Q_3}$ is the unnormalized update. Its generalized polar form is

$$
\tilde Q_3=\tilde H_{\Psi,\mathrm{pos}}\tilde Q_{p},
\qquad
\tilde H_{\Psi,\mathrm{pos}}=\sqrt{\tilde Q_3\tilde Q_3^{*}},
$$

with $\tilde H_{\Psi,\mathrm{pos}}$ Hermitian positive semidefinite and $\tilde Q_{p}$ a partial isometry. The update is

$$
\Gamma_{\tilde Q_3}(\tilde{Ϛ}_{\Psi})
=\tilde H_{\Psi,\mathrm{pos}}\tilde Q_{p}\tilde{Ϛ}_{\Psi}\tilde Q_{p}^{*}\tilde H_{\Psi,\mathrm{pos}}:
$$

the $*$-unitary factor acts first, then the positive filter.

The two classes of the preceding section are the two extremes of this family. The $*$-unitary case is $\tilde H_{\Psi,\mathrm{pos}}=e_t$ and $\tilde Q_{p}=\tilde Q_3$, with no filter. The idempotent case is $\tilde Q_3=\tilde\Pi_{\mathrm{id}}$, hence $\tilde H_{\Psi,\mathrm{pos}}=\tilde Q_{p}=\tilde\Pi_{\mathrm{id}}$: the element is on the null cone, the amplitude is rank one, and the outcome is sharp. A general invertible $\tilde Q_3$ has $\tilde H_{\Psi,\mathrm{pos}}>0$ and $\tilde Q_{p}$ $*$-unitary; the outcome is unsharp, the update is a rotation followed by a filter, and the element is neither $*$-unitary nor idempotent.

The two classes are therefore not an exhaustive partition of the acting elements; they are the endpoints and the boundary of one polar family. The reversible/irreversible dichotomy of the maps remains, but the element that acts in a single outcome can be an interior point. The algebraic selection problem is the selection of an element from this family, not a binary choice between two elements. The null cone is the boundary of the sharp case, not a third dynamics. The companion article *The Polar Decomposition of a Kraus Operator* gives the full classification, the effect formula and the worked examples.

## The Problem in Algebraic Form

Fix a state $\tilde{Ϛ}_{\Psi} \in \mathbb{B}_{\Psi}$ and an observable $\tilde H_\Psi = h_t e_t + i\vec h_\Psi$ with spectral idempotents $\tilde\Pi_{\mathrm{id},1,2} = \tfrac{1}{2}(e_t \pm i\vec u_\Psi)$ and Born probabilities $p_\pm = \langle\tilde\Pi_{\mathrm{id},1,2},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}$. The framework places three algebraic objects at our disposal:

1. **The reversible evolution** $\Gamma_{\tilde Q_3}(\tilde{Ϛ}_{\Psi}) = \tilde Q_3\tilde{Ϛ}_{\Psi}\tilde Q_3^{*}$, with $\tilde Q_3\tilde Q_3^{*} = e_t$.
2. **The two conditional outcomes** $\Gamma_{\tilde\Pi_{\mathrm{id},1,2}}(\tilde{Ϛ}_{\Psi}) = p_\pm \tilde\Pi_{\mathrm{id},1,2}$; normalized, the post-measurement state is $\tilde\Pi_{\mathrm{id},1,2}$ itself, produced on the branch labelled $\pm$.
3. **Their statistical average**, the element

$$
\boxed{\;\tilde{Ϛ}_{\Psi,d} \;=\; p_+\,\tilde\Pi_{\mathrm{id},1} + p_-\,\tilde\Pi_{\mathrm{id},2} \;=\; \tfrac{1}{2}\left(e_t + i\,(\vec u_\Psi\cdot\vec s_{\Psi})\,\vec u_\Psi\right)\;}.
$$

The third object is the fully dephased state of *Decoherence as Idempotent Projection*, restricted to the measurement direction $\vec u_\Psi$; it is developed in the next section. It is the element obtained when the outcome is not retained.

**The algebraic form of the measurement problem** is then the following demand, and its unsatisfiability within the algebra:

> The algebra contains both classes of acting element and both operations. It contains no element and no operation that selects the $*$-unitary case over the idempotent case, that selects $\tilde\Pi_{\mathrm{id},1}$ over $\tilde\Pi_{\mathrm{id},2}$, or that carries the index $\pm$ of the realised outcome. The state $\tilde{Ϛ}_{\Psi}$ determines the *numbers* $p_\pm$ but not *which* of $\tilde\Pi_{\mathrm{id},1,2}$ occurs.

The last sentence is the selection strand of the problem in algebraic form, and it is worth making exact. The outcome-indexed candidate states are the two idempotents $\tilde\Pi_{\mathrm{id},1,2}$, with weights $p_\pm$. Among elements of $\mathbb{B}_{\Psi}$ that (i) are diagonal in the pointer basis of $\vec u_\Psi$ — that is, carry no coherence between the $\tilde\Pi_{\mathrm{id},1,2}$ — and (ii) reproduce the Born probabilities, there is exactly one:

$$
\tfrac{1}{2}\left(1 + \vec u_\Psi\cdot\vec s_{\Psi}\right)\tilde\Pi_{\mathrm{id},1} + \tfrac{1}{2}\left(1 - \vec u_\Psi\cdot\vec s_{\Psi}\right)\tilde\Pi_{\mathrm{id},2} = \tilde{Ϛ}_{\Psi,d} .
$$

Condition (i) says the outcome has been decided in the pointer basis; condition (ii) says the decision has the correct statistics. The unique element satisfying both is the **mixture**, not either outcome. A single outcome is an endpoint of the pointer diameter; the statistics determine an interior point of it. Putting (i) and (ii) together determines the segment, never the endpoint, whenever $0 < p_\pm < 1$.

This is a statement about elements, and it does not by itself say that no *process* can select. The next sections make the corresponding statement about processes precise, using the dephasing channel.

## What Decoherence Supplies

The companion article *Decoherence as Idempotent Projection* constructs the dephasing channel along a pointer axis $\vec u$ at strength $p \in [0,1]$,

$$
Ξ_{\mathrm{deph},p}(\tilde{Ϛ}_{\Psi}) = (1-p)\,\tilde{Ϛ}_{\Psi} + p\left(\tilde\Pi_{\mathrm{id},1}(\vec u)\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},1}(\vec u) + \tilde\Pi_{\mathrm{id},2}(\vec u)\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},2}(\vec u)\right),
$$

with Kraus operators $\tilde M_{\mathrm{kraus},0} = \sqrt{1-p}\,e_t$ and $\tilde M_{\mathrm{kraus},1,2} = \sqrt{p}\,\tilde\Pi_{\mathrm{id},1,2}(\vec u)$, acting on the Bloch vector by

$$
\vec s_{\Psi} \;\longmapsto\; (1-p)\,\vec s_{\Psi} + p\,(\vec u\cdot\vec s_{\Psi})\,\vec u .
$$

Two properties of its fully dephased limit ($p = 1$) matter here. In the measurement setting the pointer axis is the eigendirection of the measured observable, $\vec u = \vec u_\Psi$, so that the pointer idempotents $\tilde\Pi_{\mathrm{id},1,2}(\vec u)$ coincide with the spectral idempotents $\tilde\Pi_{\mathrm{id},1,2}$ of $\tilde H_\Psi$ and $p_\pm = 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},1,2}\tilde{Ϛ}_{\Psi}^{*})$ are the Born probabilities.

**First, the fully dephased element is unique given the statistics and the absence of coherence.** At $p = 1$ the channel is

$$
Ξ_{\mathrm{deph},1}(\tilde{Ϛ}_{\Psi}) = \tilde\Pi_{\mathrm{id},1}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},1} + \tilde\Pi_{\mathrm{id},2}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},2} = p_+\,\tilde\Pi_{\mathrm{id},1} + p_-\,\tilde\Pi_{\mathrm{id},2} = \tilde{Ϛ}_{\Psi,d} ,
$$

the diagonal part of $\tilde{Ϛ}_{\Psi}$ in the pointer basis. As the preceding section showed, no other element of $\mathbb{B}_{\Psi}$ carries the Born statistics and is simultaneously coherence-free in that basis.

**Second, $\tilde{Ϛ}_{\Psi,d}$ is the outcome-weighted average of the two selection operations.** Let $\Lambda_\pm$ denote the constant (reset) channels onto the two outcomes,

$$
\Lambda_\pm(\tilde{Q}) = 2\,\mathrm{Sc}(\tilde{Q})\,\tilde\Pi_{\mathrm{id},1,2} .
$$

Each $\Lambda_\pm$ is completely positive, preserves the scalar part, and is idempotent as a channel; each is what "select the outcome $\pm$" means as an operation. For every state $\tilde{Ϛ}_{\Psi}$ (so $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}) = 1$),

$$
\boxed{\;Ξ_{\mathrm{deph},1}(\tilde{Ϛ}_{\Psi}) = p_+\,\Lambda_+(\tilde{Ϛ}_{\Psi}) + p_-\,\Lambda_-(\tilde{Ϛ}_{\Psi})\;},
$$

since $\Lambda_\pm(\tilde{Ϛ}_{\Psi}) = \tilde\Pi_{\mathrm{id},1,2}$ and $p_\pm = \langle\tilde\Pi_{\mathrm{id},1,2},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}(\tilde\Pi_{\mathrm{id},1,2}\tilde{Ϛ}_{\Psi}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, read at normalisation only. The fully dephased element is exactly the convex average of the two possible outcomes with their Born weights. Two differences between $\Lambda_\pm$ and $Ξ_{\mathrm{deph},1}$ are decisive for the problem:

- **The selection channels do not preserve the Born statistics.** $\Lambda_+$ sends every state to $\tilde\Pi_{\mathrm{id},1}$, so it assigns probability $1$ to the outcome $+$ regardless of $\tilde{Ϛ}_{\Psi}$, whereas the Born probability is $p_+$. A selection channel is a legitimate operation, but it is not a statistics-preserving description of the ensemble.
- **The dephasing channel is a conditional expectation; the selection channels are not.** $Ξ_{\mathrm{deph},1}$ is the conditional expectation that preserves the scalar part onto the commutative pointer subalgebra $A = \mathbb{C}\tilde\Pi_{\mathrm{id},1}(\vec u) \oplus \mathbb{C}\tilde\Pi_{\mathrm{id},2}(\vec u)$, hence an orthogonal projection with respect to the plain form. The reset channels $\Lambda_\pm$ are idempotent but fail the module property $\Lambda(\tilde{Q}_3\tilde{Q}\tilde{Q}_1) = \tilde{Q}_3\,\Lambda(\tilde{Q})\,\tilde{Q}_1$ for $\tilde{Q}_3, \tilde{Q}_1 \in A$; for example $\Lambda_+(\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},2}) = p_-\,\tilde\Pi_{\mathrm{id},1}$ while $\Lambda_+(\tilde{Ϛ}_{\Psi})\,\tilde\Pi_{\mathrm{id},2} = 0$. So "idempotent channel" does not by itself identify the statistics-preserving operation, and the two operations that the problem contrasts — the average and the selection — are both present in the algebra as channels, with different properties.

Geometrically the situation is exact and easy to see. Under $Ξ_{\mathrm{deph},p}$ the Bloch vector moves along a straight line toward the pointer axis; at $p = 1$ it lands on the pointer diameter at the interior point $(\vec u\cdot\vec s_{\Psi})\,\vec u$. The two outcomes are the endpoints $\pm\vec u$ of that diameter. So the passage from "the measurement has interacted with the environment" to "the measurement has an outcome" is the passage from the segment to an endpoint — a passage that the statistics-preserving channel does not make, and that the algebra does not otherwise perform. That is the sharpened algebraic statement of the "and/or" strand of the measurement problem.

## The Selection Step

The selection step, stated algebraically, is the choice of one Kraus branch of the measurement. The measurement channel in the framework is

$$
\tilde{Ϛ}_{\Psi} \;\longmapsto\; \tilde\Pi_{\mathrm{id},1}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},1} + \tilde\Pi_{\mathrm{id},2}\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},2} = \tilde{Ϛ}_{\Psi,d} ,
$$

and its two summands are the two unnormalized branches, with scalar parts $p_\pm/2$. The physical measurement outcome is obtained by retaining one branch and renormalizing; the renormalized branch is $\tilde\Pi_{\mathrm{id},1,2}$. The framework therefore contains the conditional operation, and it contains the unconditional channel; what it does not contain is the fact of which branch occurred.

Three observations keep this honest.

**The statistics are a function of the state; the outcome is not.** The element $\tilde{Ϛ}_{\Psi}$ determines the pair $(p_+, p_-)$ — a point of the probability simplex — but not the realised index $\pm$. No element of $\mathbb{B}_{\Psi}$ at the single-qubit level carries that index: the two outcomes are the endpoints $\pm\vec u$ of the pointer diameter, they exist as elements of the state space, and $\tilde{Ϛ}_{\Psi}$ carries no label saying which of them occurred. This is the algebraic interpretation of the standard observation that a mixture (proper or improper) does not single out an outcome.

**Enlarging the algebra does not remove the demand; it relocates it.** The index can be carried by a record — an apparatus, or an environment — and in the framework a record is another element of the algebra, which means passing to a tensor product $\mathbb{B}\otimes\mathbb{B}$ (equivalently, a state in $\mathbb{B}_{\Psi}^{(A)}\otimes\mathbb{B}_{\Psi}^{(B)}$). The joint state can be taken pure, and its reduced states can be the mixtures $\tilde{Ϛ}_{\Psi,d}$. But the same structure then reappears one level up: the joint object contains the correlations and no rule selecting a definite record value. This is the von Neumann chain in algebraic form. The framework has no algebraic fixed point that terminates it, because the operation that would terminate it — selection — is exactly what is missing.

**The framework's treatment is single-qubit.** The apparatus, the environment, and the macroscopic record are many-body objects; the framework as developed is a single-qubit formalism extended to finite tensor products, and the many-particle, field-theoretic setting in which a realistic apparatus would live is listed among its open problems (*Quantum Physics in Biquaternionic Form*, *Introduction to the Biquaternion Universe*). The algebraic statement of the selection problem given here is therefore the selection problem *for a qubit*; the apparatus version is inherited by tensor product and not developed. This limitation is recorded rather than papered over: the strand of the measurement problem that concerns a macroscopic apparatus is not addressed at the level the framework currently supports.

## The Preferred Basis and the Cut

The preferred-basis strand appears in the framework in a precise and limited form. The pointer direction $\vec u$ is an input to the dephasing channel and to the observable whose idempotents figure in the measurement. The algebra supplies, once $\vec u$ is given, the pointer idempotents, the commutative pointer subalgebra $A$, its $\mathrm{U}(1)$ phase symmetry, the fixed states, and the decaying coherences. It does not supply $\vec u$: *Decoherence as Idempotent Projection* states this limitation explicitly, and its reason is structural. The direction is fixed by the system–environment interaction, and the algebra of the operational description represents the consequence of that interaction (the channel and the subalgebra) without containing the interaction dynamics. So the preferred-basis problem is neither sharpened into a solution nor worsened: it is located, unchanged, at the point where the direction enters as data.

The cut strand behaves similarly. In the standard formulation the cut is a boundary between a quantum description and a classical description. In the framework the corresponding choice is the choice of acting element at each step — $*$-unitary or idempotent. That is a reformulation of the same freedom, not a derivation of it. The framework contains no condition that says when an interaction counts as a measurement; a physical measurement interaction of a system with an apparatus is, microscopically, a $*$-unitary interaction of the larger system, with the idempotent two-sided operator an effective description of the record. The idempotent is therefore a bookkeeping element for the outcome, not a second microscopic dynamics. That the two classes of element sit in one algebra does not say which one a given physical process realises.

## What the Reformulation Changes

The changes are changes in statement, not in physics, and they are worth setting out exactly.

1. **"Two incompatible dynamics" becomes "one operation form, two element types."** The standard problem is often stated as a clash between $*$-unitary evolution and projective collapse, two postulates of different character. In the framework both are $\Gamma_{\tilde{Q}_3}$ for $\tilde{Q}_3$ $*$-unitary or idempotent, and the dichotomy is a property of $\tilde{Q}_3$. This does not remove the dichotomy and does not fix the cut; it changes what is primitive in its statement. Whether it reduces a "postulate count" is a question about exposition, not about the world.

2. **The mixedness of the decohered state is one scalar, and the residual gap is geometric.** $\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi} = \tfrac{1}{4}(|\vec s_{\Psi}|^2 - 1)e_t$ measures the loss of idempotency, and full dephasing is the conditional expectation that preserves the scalar part onto the pointer subalgebra. The gap between "mixture" and "outcome" is then exactly the gap between an interior point of the pointer diameter and its endpoints. This is a clean and exact way to state that strand; it is a picture, not a mechanism.

3. **The statistics-preserving and selection operations are separated exactly.** $Ξ_{\mathrm{deph},1}$ is the unique coherence-free, statistics-preserving element-assignment, and for a state $\tilde{Ϛ}_{\Psi}$ it is the convex average $p_+\Lambda_+ + p_-\Lambda_-$ of the two selection channels. The framework thus exhibits, as algebraic objects, both what decoherence gives and what it does not give, and the relation between them. This is a sharpening of the standard statement, not a change in its content.

4. **States and observables in one space make the provenance-blindness of the state explicit.** A state is an element of $\mathbb{B}_{\Psi}$, and distinct preparations with the same Bloch vector give the same element. The framework thus makes it a statement about one subspace that no element distinguishes a proper from an improper mixture; the record that would distinguish them is not in $\tilde{Ϛ}_{\Psi}$. This is inherited from *Quantum Physics in Biquaternionic Form* and *States, Observables and the Born Weight*, and it is a particularly direct statement of why the "and/or" problem is not a defect of bookkeeping.

5. **The form of the Born rule is algebraic.** The probabilities $p_\pm$ are the normalised Hermitian form $\langle\tilde\Pi_{\mathrm{id},1,2},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}$, whose doubled value $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},1,2}\tilde{Ϛ}_{\Psi}^{*})$ is the matrix trace of the $2\times2$ image. As the companion article *The Born Rule from the Hermitian Form — Derivation and Comparison* argues, this derives the **form** of the rule and the objects it relates, not its empirical content: the identification of the pairing with observed frequency is not an algebraic consequence.

## What the Reformulation Does Not Change

The reformulation does not, and is not presented as, resolving the measurement problem. Explicitly, it does **not**:

- **Select an outcome.** No element of $\mathbb{B}_{\Psi}$ and no operation in the algebra makes the realised outcome a function of the state. The statistics are determined; the outcome is not. This is the selection problem, restated and not solved.
- **Derive the preferred basis.** The pointer direction $\vec u$ is an input; the framework represents einselection's structure but not its dynamics.
- **Fix the cut.** The choice of acting element is the framework's form of the cut, and it is not derived.
- **Explain probability.** The pairing formula gives the numbers; it does not explain why they are frequencies or why a deterministic formalism has probabilities. This is the same division of labour as in the Born-rule article.
- **Terminate the regress.** Enlarging to a tensor product with a record relocates the selection demand; it does not satisfy it.
- **Distinguish the standard interpretations.** The framework is compatible with a structural interpretation and is not committed to Copenhagen, many-worlds, relational, or collapse interpretations; nothing in the algebra decides among them. In particular, the algebra contains both the $*$-unitary and the idempotent descriptions of a measurement, and it does not say which describes the world.
- **Predict anything new.** As with the rest of the framework, the empirical content of standard quantum physics is reproduced, and the question of a distinguishing prediction is open. A reformulation with the same predictions cannot settle an empirical dispute.
- **Host a collapse model.** A dynamical-collapse model — the GRW and Diósi–Penrose proposals, in which the evolution itself is modified so that a definite outcome is produced at a rate — would supply the selection rule the algebra lacks. The algebra cannot carry one: obstruction O18 of the catalogue records that it contains no time and no Hamiltonian, and a collapse model is a modification of the time evolution, so a rate cannot even be written. The zero-divisor cone is not a substitute. It is a static subset of the algebra, its membership is a property of an element and not of a process, and nothing in it supplies the stochastic term a collapse model needs.

The honest summary is a division of labour. The algebraic form makes the *structure* of the problem unusually explicit: one operation form, two element types, a statistics-preserving average whose output is a mixture, and a selection operation that is not a function of the state. It does not make the problem go away, and the gap left open is exactly the gap that was there before, now with a name in the algebra: the element that would have to select is not in the algebra.

## Summary

The measurement problem, stated in the framework's own terms, is the demand that the biquaternion algebra supply a criterion for measurement — and its unsatisfiability. The framework offers a single operation form, $\tilde{Q} \mapsto \tilde{Q}_3\tilde{Q}\tilde{Q}_3^{*}$, with the acting element either $*$-unitary ($\tilde Q_3\tilde Q_3^{*} = e_t$, reversible evolution) or Hermitian idempotent ($\tilde\Pi_{\mathrm{id}}^2 = \tilde\Pi_{\mathrm{id}} = \tilde\Pi_{\mathrm{id}}^{*}$, the projective two-sided operator). The Born rule is the normalised Hermitian form $\langle\tilde\Pi_{\mathrm{id}},\tilde H_\Psi\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}$, that is $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi^{*}) = 2\langle\tilde\Pi_{\mathrm{id}},\tilde H_\Psi\rangle_{*}$ at normalisation. The $*$-unitary evolution produces no definite outcome; the idempotent two-sided operator produces one but comes with no rule selecting which idempotent acts, and no rule selecting the idempotent case over the $*$-unitary case.

Decoherence, in the framework's worked dephasing model, is the channel $Ξ_{\mathrm{deph},p}$ of *Decoherence as Idempotent Projection*. At full strength it is the trace-preserving conditional expectation onto the pointer subalgebra, and it is the unique coherence-free assignment that reproduces the Born statistics: its output is the mixture $\tilde{Ϛ}_{\Psi,d} = p_+\tilde\Pi_{\mathrm{id},1} + p_-\tilde\Pi_{\mathrm{id},2}$, which, for a state $\tilde{Ϛ}_{\Psi}$, is the convex average $p_+\Lambda_+ + p_-\Lambda_-$ of the two selection channels. The mixture is an interior point of the pointer diameter; the outcomes are its endpoints. Decoherence supplies the statistics and the segment, not the endpoint and not the index.

What the reformulation changes is the form of the statement: two dynamics become one operation form over two element types; the mixture-versus-outcome gap becomes a segment-versus-endpoint gap; the statistics-preserving and selection operations are separated exactly; the provenance-blindness of the state becomes a statement about one subspace; and the form of the Born rule is algebraic. What it does not change is the physics or the difficulty: no outcome is selected, no preferred basis is derived, no cut is fixed, no probability is explained, no regress terminated, no interpretation decided, and no prediction changed. The algebraic form is a sharpened statement of the measurement problem, not a solution to it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (states and observables) |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (generators of reversible evolution) |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\tilde{Ϛ}_{\Psi} = \tfrac{1}{2}(e_t + i\vec s_{\Psi})$ | State, $\|\vec s_{\Psi}\| \leq 1$ (Bloch ball) |
| $\tilde H_\Psi = h_t\,e_t + i\vec h_\Psi$ | Hermitian observable |
| $\tilde\Pi_{\mathrm{id},1,2}(\vec u) = \tfrac{1}{2}(e_t \pm i\vec u)$ | Idempotent (pure state, projective outcome) |
| $2\langle\tilde\Pi_{\mathrm{id}},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi)$ | Born weight at normalisation |
| $p_\pm = 2\langle\tilde\Pi_{\mathrm{id},1,2}(\vec u_\Psi),\tilde{Ϛ}_{\Psi}\rangle_{*}$ | Outcome probabilities |
| $\vec u_\Psi = \vec h_\Psi/\|\vec h_\Psi\|$, $\vec u$ | Measurement and pointer directions |
| $\Gamma_{\tilde{Q}_3}(\tilde{Q}) = \tilde{Q}_3\tilde{Q}\tilde{Q}_3^{*}$ | Conjugation; $*$-unitary evolution (when $\tilde Q_3\tilde Q_3^{*}=e_t$) or projective two-sided operator ($\tilde{Q}_3 = \tilde\Pi_{\mathrm{id},1,2}$) |
| $\tilde Q_3=\tilde H_{\Psi,\mathrm{pos}}\tilde Q_{p}$, $\tilde H_{\Psi,\mathrm{pos}}=\sqrt{\tilde Q_3\tilde Q_3^{*}}$ | Polar form of the acting element; $\tilde H_{\Psi,\mathrm{pos}}\ge0$, $\tilde Q_{p}$ a partial isometry |
| $\Gamma_{\tilde Q_3}(\tilde{Ϛ}_{\Psi})=\tilde H_{\Psi,\mathrm{pos}}\tilde Q_{p}\tilde{Ϛ}_{\Psi}\tilde Q_{p}^{*}\tilde H_{\Psi,\mathrm{pos}}$ | $*$-Unitary backaction followed by the positive filter |
| $\tilde Q_3\tilde Q_3^{*} = e_t$ | $*$-Unitary element (reversible evolution) |
| $\tilde\Pi_{\mathrm{id},1,2}^2 = \tilde\Pi_{\mathrm{id},1,2} = \tilde\Pi_{\mathrm{id},1,2}^{*}$ | Hermitian idempotent (orthogonal projection; irreversible) |
| $\tilde{Ϛ}_{\Psi,d} = p_+\tilde\Pi_{\mathrm{id},1} + p_-\tilde\Pi_{\mathrm{id},2}$ | Fully dephased state (pointer-diagonal) |
| $Ξ_{\mathrm{deph},p}$ | Dephasing channel along $\vec u$ at strength $p$ |
| $\Lambda_\pm(\tilde{Q}) = 2\,\mathrm{Sc}(\tilde{Q})\tilde\Pi_{\mathrm{id},1,2}$ | Selection (reset) channels onto the outcomes |
| $A = \mathbb{C}\tilde\Pi_{\mathrm{id},1} \oplus \mathbb{C}\tilde\Pi_{\mathrm{id},2}$ | Pointer (commutative) subalgebra |
| $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}^2)$ | Purity; $= \tfrac{1}{2}(1 + \|\vec s_{\Psi}\|^2)$ |
| $\tilde{Ϛ}_{\Psi}^2 - \tilde{Ϛ}_{\Psi} = \tfrac{1}{4}(\|\vec s_{\Psi}\|^2 - 1)e_t$ | Deviation from idempotency (mixedness) |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- [The Biquaternion Eigenvalue Decomposition](../../../articles_maths/the-biquaternion-eigenvalue-decomposition.html), for the Hermitian case and the normality criterion behind the Born pairing.
- [Biorthogonal Quantum Mechanics and the Biquaternion Spectrum](../../../articles_physics/biorthogonal-quantum-mechanics-and-the-biquaternion-spectrum.html), for the biorthogonal weights that a non-normal observable would need.
- [The Polar Decomposition of a Kraus Operator: Effect, Backaction and the Measurement Boundary](../../../articles_physics/the-polar-decomposition-of-a-kraus-operator-effect-backaction-and-the-measurement-boundary.html), for the strength and backaction of the acting element and the null-cone boundary of the sharp case.
- John von Neumann, *Mathematical Foundations of Quantum Mechanics* (Princeton, 1932), for the projection postulate, the density matrix, and the regress that bears his name.
- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the foundational statement of the two evolutions.
- Asher Peres, *Quantum Theory: Concepts and Methods* (Kluwer, 1995), for non-selective versus selective measurement, the Bloch-ball geometry, and the measurement problem as a statement about ensembles.
- W. H. Zurek, "Decoherence, einselection, and the quantum origins of the classical," *Reviews of Modern Physics* **75** (2003) 715, for pointer bases, einselection, and the measurement problem in the decoherence setting.
- E. Joos and H. D. Zeh, "The emergence of classical properties through interaction with the environment," *Zeitschrift für Physik B* **59** (1985) 223, for the original environment-induced selection of a preferred basis.
- K. Kraus, *States, Effects, and Operations* (Springer, 1983), for measurement as a completely positive map with classical outcomes, and for conditional expectations.
- D. Petz, *Quantum Information Theory and Quantum Statistics* (Springer, 2008), for conditional expectations that preserve a trace and the fixed-point structure of completely positive maps.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the Kraus representation, the dephasing channel, and the reset channel.
- The companion articles of this series: [Quantum Physics in Biquaternionic Form](quantum-physics-in-biquaternionic-form.html), [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html), [Decoherence as Idempotent Projection](../../../articles_physics/decoherence-as-idempotent-projection.html), [The Quantum–Classical Divide in the Biquaternion Framework](../../../articles_physics/the-quantum-classical-divide-in-the-biquaternion-framework.html), and [Entangled Subsystems in the Biquaternion Framework](entangled-subsystems-in-the-biquaternion-framework.html).
