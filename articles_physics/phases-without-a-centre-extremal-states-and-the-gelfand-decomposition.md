# __Phases Without a Centre: Extremal States and the Gelfand Decomposition of the Field Algebra__

----> <a href="../articles_physics_simplified/phases-without-a-centre-extremal-states-and-the-gelfand-decomposition_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra is central simple. Its centre is the complex scalars, its only central idempotents are $0$ and the identity, and it has one irreducible module. *The Material-Informational Split as a Superselection Structure* proves this and draws the conclusion that the framework has no superselection sectors of the standard kind. The proof is correct.

The conclusion does not extend to a quantum field theory, and the reason is not that the proof is weak. It is that a field theory's algebra of observables is not $\mathbb{B}$.

**The claim.** Central simplicity forbids one thing and permits another. It forbids a decomposition of the algebra by central projections, and therefore forbids superselection in the strict sense on the finite algebra. It does not forbid a theory from having several phases. A phase structure is a statement about the set of states, not about the centre of an algebra, and the two are independent: an algebra with a trivial centre can carry many extremal states with disjoint representations, and a phase decomposition can be built without any central projection at all.

**The mechanism, stated once.** The continuum construction decomposes its correlations by applying the Gelfand transform to a commutative algebra and the Riesz–Markov theorem to its dual. The label of a phase is a character of a commutative algebra, not an idempotent of $\mathbb{B}$. A character is multiplicative and a projection is idempotent; a central projection must act as $0$ or $1$ in each irreducible representation, so it can never split one, whereas two characters give two states that no projection joins. That is why phases survive the absence of a centre.

**What this article does.** It states the finite result precisely, states the objection and answers it, gives the Gelfand construction and the infinite-volume limit, and closes with the corrected statement that the superselection article needs. The companion articles are *Continuum Yang–Mills Without a Measure* and *The Osterwalder–Schrader Axioms in Biquaternionic Form*, which produce the correlations and the axioms that this article reads as a state space.

## What the Superselection Article Proved

Four statements, each exact.

**The centre is the scalars.** An element commutes with the whole algebra exactly when it is a complex multiple of the identity. Solving $[X,e_\mu]=0$ for $\mu=t,x,y,z$ in the eight real parameters of $X$ gives a linear system of rank six and nullity two, and two real dimensions are one complex dimension: $Z(\mathbb{B})=\mathbb{C}e_t$.

**The central idempotents are two.** An idempotent in the centre is a complex number $z$ with $z^{2}=z$, hence $z\in\{0,1\}$. There is no third.

**The algebra is simple.** $\mathbb{B}\cong M_2(\mathbb{C})$ has no two-sided ideal except $0$ and the whole algebra.

**There is one irreducible module.** A simple finite-dimensional algebra over $\mathbb{C}$ has a unique simple module up to isomorphism, and here it is the defining module.

**What follows for the states.** A state on $M_2(\mathbb{C})$ is a density matrix, and a density matrix is a mixture of rank-one projections. Every pure state is a vector state of the defining module, so every pure state lies in the one irreducible representation. There are no two disjoint representations, hence no superselection sectors, and this is not a convention but a theorem about a finite-dimensional simple algebra.

**What this looks like.** The state space is the Bloch ball. Its extremal points are the surface, the pure states; its interior points are mixtures. The ball is not a simplex, so a mixed state has many decompositions into pure states: the maximally mixed state is $\tfrac12\mathbb{1}$, and it is the average of $\lvert+\rangle$ and $\lvert-\rangle$ as well as the average of $\lvert0\rangle$ and $\lvert1\rangle$. Two decompositions, one state, and no preferred one. That non-uniqueness *is* the absence of superselection, read on the state space: where a decomposition is unique the algebra is commutative, and where it is not unique the algebra is a factor.

## Why a Trivial Centre Does Not Mean One Sector

The step that must not be taken is from "the centre is trivial" to "there is one phase". Three reasons, in increasing order of force.

**Disjointness is not centrality.** Two states are disjoint when no vector in the GNS space of one represents the other, equivalently when the representations are unitarily inequivalent. Centrality of projections is a property of the algebra. Disjointness is a property of a pair of states. A central projection separates two representations when it is $0$ on one and $1$ on the other, so centrality is sufficient for a separation across representations; but disjointness does not require a central projection, and in the cases that matter none exists.

**Simplicity does not exclude inequivalent representations.** A simple C*-algebra can have many unitarily inequivalent irreducible representations. What protects the finite case is not simplicity but Stone–von Neumann: for finitely many canonical degrees of freedom every regular irreducible representation of the commutation relations is unitarily equivalent to the Schrödinger one. $\mathbb{B}$ is the finite side of that theorem. A field theory has infinitely many degrees of freedom and sits on the other side, where inequivalence is the rule rather than the exception.

**The phase decomposition does not use a centre.** The decomposition of the continuum correlations is obtained by Gelfand duality on a commutative algebra. Commutative algebras are the case where the state space *is* a simplex, so the decomposition is unique, and uniqueness is obtained at the price of working with an algebra that has a large centre. The noncommutative field algebra need not be touched at all.

**The summary of the three.** Central simplicity answers the question "does $\mathbb{B}$ decompose into non-interfering ideals?" with no. It does not answer the question "does the theory have several phases?" with no, because that question is about the set of states of a different algebra, and because the decomposition that produces the phases is commutative and therefore has nothing to do with the centre.

## States, Extremal Points and the Simplex

Three notions, stated once, because the rest of the article uses them.

**The state space.** The states of a unital C*-algebra are the positive normalized linear functionals. They form a convex set, compact in the weak-* topology when the algebra is unital. A state is extremal, or pure, when it is not a nontrivial convex combination of two other states.

**The commutative case.** When the algebra is commutative and unital, it is $C(\mathcal{X})$ for a compact Hausdorff space $\mathcal{X}$, the Gelfand spectrum. Its characters are the evaluations at points. States correspond to Radon probability measures on $\mathcal{X}$ by the Riesz–Markov theorem, and the extremal states are exactly the point evaluations. The state space is a simplex: every state has one and only one decomposition into extremal states, namely its measure.

**The finite model of the simplex.** For $\mathbb{C}^{2}$ as a commutative algebra, the spectrum is two points, the characters are the two evaluations, and the states are $\omega_t=t\,\delta_+ +(1-t)\,\delta_-$ for $t\in[0,1]$. A state at $0<t<1$ is the midpoint of two other states, $\omega_t=\tfrac12(\omega_{t+\varepsilon}+\omega_{t-\varepsilon})$, and the states at $t=0$ and $t=1$ are not. The check is one line and it was run at $t=0$, $0.25$, $0.5$ and $1$: the two endpoints are the only extremal points, and the decomposition of an interior point is unique because the value $t$ is unique.

**The contrast with the ball.** On $M_2(\mathbb{C})$ the extremal points are the surface of the Bloch ball, and an interior point has a continuum of decompositions into pure states. The simplex is the commutative geometry; the ball is the factor geometry. A phase decomposition is available exactly where the simplex is.

## The Gelfand Route in the Infinite-Volume Limit

The construction that produces phases is the following, and it is the assessment's, not this article's.

**The algebra fed to Gelfand.** Take the C*-algebra generated by the time translations of the field words, restricted to the subspace of the Osterwalder–Schrader Hilbert space spanned by vacuum states, with the output projected back to that subspace. The algebra is commutative, and commutativity is what makes the Gelfand transform available.

**The decomposition.** Gelfand gives an isomorphism of that algebra with the continuous functions on its compact spectrum $\mathcal{X}$, and Riesz–Markov turns each state into a probability measure $\digamma_{\mathrm{msr}}$ on $\mathcal{X}$. Applied to the mixed correlation function of a subsequential limit,

$$
S_{\mathrm{mix}}(v;x)=\int_{\mathcal{X}}S_{\xi}(v;x)\,d\digamma_{\mathrm{msr}}(\xi),
$$

with $S_{\xi}$ the component correlation at the character $\xi$. Each component clusters, and each component satisfies the axioms of *The Osterwalder–Schrader Axioms in Biquaternionic Form*. The measure $\digamma_{\mathrm{msr}}$ is the phase decomposition.

**What each object is.** $\mathcal{X}$ is the set of phases, a compact Hausdorff space. A point $\xi$ is a pure phase. A measure $\digamma_{\mathrm{msr}}$ with more than one point in its support is a mixture. The components are the extremal correlations, and the mixed correlation is their barycentre.

**The logic in one line.** The decomposition exists because the algebra is commutative; the algebra is commutative because it is built from translations projected to the vacuum subspace; and nothing in the argument refers to the centre of $\mathbb{B}$. A reader who looks for central projections will not find them, and the decomposition does not need them.

## The Two Limits and the Set of Phases

The set of phases is produced by the infinite-volume limit, and the limit is only subsequential.

**The compactness.** The states of a unital C*-algebra form a weak-* compact convex set. A sequence of finite-volume states therefore has weak-* cluster points, and every cluster point is a state. The set of cluster points is the set of candidate phases. Reflection positivity and the estimates of the ultraviolet limit are what make the sequence bounded and equicontinuous in the first place, so that the compactness is not vacuous.

**The failure of uniqueness, read as non-commutation.** The two limits — volume to infinity and symmetry-breaking parameter to zero — do not commute. The smallest model in which this is visible is the mean-field magnet, $m=\tanh\big((m+h)/T\big)$, at $T=0.8$ below its critical temperature $1$. The magnetization is

| field $h$ | magnetization $m$ |
|---|---|
| $10^{-1}$ | $0.8161560325$ |
| $10^{-2}$ | $0.7257488884$ |
| $10^{-3}$ | $0.7120275770$ |
| $10^{-6}$ | $0.7104134091$ |

so the one-sided limits as $h\to0_{\pm}$ are $\pm0.7104118$, and the state at exactly zero field is the symmetric mixture with magnetization zero. Taking the volume to infinity first and then removing the field gives one of the two pure phases; removing the field first and then taking the volume gives the mixture. The two orders give different states of one model, and the difference is exactly the non-commutation.

**What the mixture is.** The symmetric state is $\tfrac12(\omega_+ +\omega_-)$, an average of two extremal states. It is a perfectly good state, and its GNS representation is the direct sum of the two pure ones. That is the operational content of "the limit is only subsequential": the subsequence chooses which pure phase, and the mixture is what one gets without choosing.

**Where the biquaternion enters.** Nowhere in this mechanism, and that is the point. The mechanism is the theory of states on a C*-algebra. What the algebra supplies is the carrier on which the fields are built and the grading that organises the sectors, and neither is used by the Gelfand argument. The honest statement is that the phase structure is imported, and the article says so rather than dressing it in the algebra's vocabulary.

## Why the Centre of $\mathbb{B}$ Is Not the Label

The temptation is to label a phase by an element of the centre. It cannot work, and the reason is short.

**A central projection is constant on each irreducible representation.** If $P$ is central and $\pi$ is irreducible, $\pi(P)$ commutes with $\pi(\mathbb{B})$, which is all of the bounded operators on the module, so $\pi(P)$ is a scalar. Since $P^{2}=P$, the scalar is $0$ or $1$. A central projection therefore either annihilates a representation or is the identity on it; it never splits one, and it never distinguishes two states within one.

**The centre of $\mathbb{B}$ is one-dimensional.** Its idempotents are $0$ and $e_t$, and $e_t$ is the identity. There is no third, so there is no central projection that could separate anything.

**A character is not a projection.** A character is a multiplicative linear functional, $\xi(AB)=\xi(A)\xi(B)$. It is not idempotent, it is not an element of the algebra, and it acts on the algebra by evaluation. Two characters of a commutative algebra give two states that are mutually singular, hence disjoint, and no projection of the algebra joins them. This is the object that labels a phase.

**The table of the two labels.**

| | central projection $P\in Z(\mathcal{A})$ | character $\xi$ of a commutative $\mathcal{A}$ |
|---|---|---|
| what it is | an idempotent in the algebra | a multiplicative functional on the algebra |
| acting on an irreducible representation | $0$ or $1$, never a split | not an element, so it does not act |
| separating two states | only across inequivalent representations | across points of the spectrum |
| available in $\mathbb{B}$ | $0$ and $e_t$ only | none, because $\mathbb{B}$ is not commutative |
| what it labels | a superselection sector | a phase |

**The consequence.** A phase is a point of the spectrum of a commutative algebra of observables. The centre of the noncommutative algebra is the wrong object for the job, and its triviality is not evidence about the phases.

## The Corrected Statement

The superselection article's conclusion is correct as it stands and needs one qualification of scope. The qualification is a sentence in that article, and it is this.

**The finite statement.** For the finite-dimensional algebra $\mathbb{B}$: the centre is $\mathbb{C}e_t$, the central idempotents are $0$ and $e_t$, the algebra is central simple, the defining module is the unique simple module, and the state space is the Bloch ball with one irreducible representation behind it. There are no superselection sectors of the standard kind on $\mathbb{B}$. This is a theorem and it is not weakened here.

**The qualification.** A quantum field theory's algebra of observables is not $\mathbb{B}$. It is generated by $\mathbb{B}$-valued fields over regions and is infinite-dimensional, and its state space is not the Bloch ball. Central simplicity of the fibre does not pass to it, and it does not need to: a factor algebra can carry many extremal states with inequivalent representations, and that is what an infinite-volume limit taken subsequentially produces. The absence of central idempotents in $\mathbb{B}$ is therefore not evidence for or against a phase structure in the continuum theory.

**What carries over and what does not.** The grading carries over, because it is a statement about the operations and not about the decomposition of the state space: every congruence preserves both sectors, and that is independent of dimension. The irreducibility of the state space does not carry over, because it is a finite-dimensional fact protected by Stone–von Neumann. The correct reading of the split is therefore: a grading of the operations at every scale, and a decomposition of the state space at no scale that has been constructed.

**Why the correction is not a retraction.** The original conclusion is about the algebra the article studies. The correction says which algebra that is and what lies outside it. A reader who took "the framework has no superselection sectors" as a statement about the continuum theory was reading a finite-dimensional theorem as a statement about a limit, and the correction is the sentence that prevents the misreading.

## What the Algebra Supplies

**Supplied, and checked.** The centre as the scalars, with nullity two for the eight real parameters, which is one complex dimension; the absence of a third central idempotent; the simplicity of the algebra and the uniqueness of its simple module; the Bloch ball as the state space and its surface as the pure states; the grading of the operations, which is what survives at every scale; and the two sectors' behaviour under the real structure, which is the algebraic form of the reflection used by the axioms.

**Imported, and left visible.** The quasi-local algebra of a field theory and its net of local algebras; the weak-* topology on the state space and its compactness; the Gelfand transform and the Riesz–Markov theorem; the phase decomposition and the proof that the components cluster; the Choquet theory of the decomposition; and the infinite-volume limit itself, which is the compactness argument of the companion article.

**Not supplied.** Whether the continuum theory has more than one phase; whether a given subsequential limit is pure or mixed; whether the vacuum is unique; and whether the split of the two sectors organises the phase structure in any way. Each is a question about a limit, and the algebra of the fibre does not answer questions about a limit.

## Summary

The biquaternion algebra is central simple, its centre is the complex scalars, and its only central idempotents are $0$ and the identity. Its state space is the Bloch ball, with one irreducible representation behind it, and there are no superselection sectors of the standard kind on it. All of this is exact.

It does not imply that a quantum field theory built on the algebra has one phase. A phase is a character of a commutative algebra of observables, not a central projection of the field algebra. The continuum construction decomposes its correlations by Gelfand duality on a commutative algebra, and the label of a phase is a point of that algebra's spectrum; no central projection is involved and none is needed.

The infinite-volume limit is only subsequential, and the set of its cluster points is the set of phases. The smallest model in which the two limits fail to commute is the mean-field magnet at $T=0.8$, where the one-sided limits are $\pm0.7104118$ and the symmetric state is their average. The mixture is a state, its representation is the direct sum of the two pure ones, and that is what "several phases without a centre" means.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Z(\mathbb{B})=\mathbb{C}e_t$ | Centre; nullity two over the eight real parameters |
| $M_2(\mathbb{C})\cong\mathbb{B}$ | Central simple; one irreducible module |
| $\omega$ | A state: a positive normalized linear functional |
| $\omega_t=t\delta_++(1-t)\delta_-$ | States of the commutative model $\mathbb{C}^{2}$; extremal at $t=0,1$ |
| $\mathcal{X}$ | Gelfand spectrum of the commutative algebra; the set of phases |
| $\xi\in\mathcal{X}$ | A character; a pure phase |
| $\digamma_{\mathrm{msr}}$ | Probability measure on $\mathcal{X}$; the phase decomposition |
| $S_{\xi}$, $S_{\mathrm{mix}}$ | Component correlation and its barycentre |
| $\omega_\pm$, $m=\pm0.7104118$ | The two pure phases of the mean-field model at $T=0.8$ |
| $\tfrac12(\omega_++\omega_-)$ | The symmetric mixture; magnetization zero |

## Further Reading

- G. Choquet, *Lectures on Analysis*, Vol. 2 (Benjamin, 1969), for the integral representation of points of a convex set and the sense in which a simplex has a unique one.
- R. V. Kadison and J. R. Ringrose, *Fundamentals of the Theory of Operator Algebras*, Vol. 1 (Academic Press, 1983), for states, the weak-* topology and the compactness of the state space.
- J. B. Conway, *A Course in Functional Analysis* (Springer, 1990), for the Gelfand transform and the Riesz–Markov theorem in the form used here.
- O. Bratteli and D. W. Robinson, *Operator Algebras and Quantum Statistical Mechanics*, Vol. 1 (Springer, 1987), for the simplex of states of a commutative algebra and the decomposition of a state into extremal ones.
- R. Haag, *Local Quantum Physics* (Springer, 1996), for the quasi-local algebra, the inequivalence of representations in the infinite-volume limit, and the interpretation of a phase as a state.
- R. F. Streater, "Outline of axiomatic relativistic quantum field theory," *Reports on Progress in Physics* **38** (1975) 771–846, for superselection rules stated in terms of the centre and their relation to inequivalent representations.
- J. Glimm and A. Jaffe, *Quantum Physics: A Functional Integral Point of View* (Springer, 1987), for the infinite-volume limit of lattice states and the phase decomposition.
- *Yang–Mills equations assessment* (assessment document held with the project), for the phase decomposition by Gelfand duality and the Riesz–Markov theorem, and for the statement that clustering of the mixture would identify its components. The statement is transcribed and not re-proved here.
- Companion articles: [The Material-Informational Split as a Superselection Structure](the-material-informational-split-as-a-superselection-structure-in-biquaternionic-form.html), for the finite-dimensional theorem this article scopes; [Continuum Yang–Mills Without a Measure](continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit.html), for the subsequential limit whose cluster points are the phases; [The Osterwalder–Schrader Axioms in Biquaternionic Form](the-osterwalder-schrader-axioms-in-biquaternionic-form.html), for clustering and the vacuum it fixes; [The Hermitian GNS Construction in the Biquaternion Framework](the-hermitian-gns-construction-in-the-biquaternion-framework.html), for the GNS space of a state; and, in the mathematical corpus, [Cones, Extremal Rays and the Choquet Theory](../articles_maths/cones-extremal-rays-and-the-choquet-theory.html) and [Involutive Banach Algebras and the Gelfand–Naimark Theorem](../articles_maths/involutive-banach-algebras-and-the-gelfand-naimark-theorem.html) for the two theorems the construction rests on.
