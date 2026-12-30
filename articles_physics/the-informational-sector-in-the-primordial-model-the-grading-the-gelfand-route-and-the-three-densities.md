# __The Informational Sector in the Primordial Model: The Grading, the Gelfand Route, and the Three Densities__

----> <a href="../articles_physics_simplified/the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** This category's instance of *The Informational Sector*. The construction — the tensor product, the partial trace, the three obstructions, the entropy chain — is stated once, in *Biquaternion Universe Material Physics*, §*The Informational Sector*, and is not restated here. What this category adds is the one place in the series where the split between material and informational is **not a choice of factorisation**, and the consequence is that reduction here is not a partial trace at all.

**The two claims.**

1. **The split is a grading and not a superselection structure.** The three things a superselection structure is expected to supply are present in a weak form: the split is the $\pm1$ eigenspace decomposition of an involution, no operation of the conjugation type maps one summand into the other, and the relative phase between the summands is unobservable. The two things that make a superselection structure *strict* are absent: the algebra is central simple, its centre is $\mathbb{C}\mathrm I$, and it has one irreducible module. So there is no central projection and no sector decomposition.
2. **A trivial centre does not mean one sector.** A phase structure is a statement about the set of states and not about the centre of an algebra, and the two are independent. The mechanism is the Gelfand transform, its labels are characters and not idempotents, and it has a number: in the mean-field magnet at $T=0.8$ the one-sided limits as the field is removed are $\pm0.7104118$, and the state at exactly zero field is the symmetric mixture between them.

**The third statement, which is the slot's own question.** What can the three densities be entangled with? The answer follows from the first claim and is narrower than the general count: a reduction that is a Gelfand decomposition rather than a partial trace does not produce a reduced state of a subsystem, so **entanglement between the material and the informational sector is not a finite-algebra notion at all**. Within $\mathbb{B}_\Psi$ the general construction applies unchanged, because there the objects are density matrices and the reduction is a partial trace.

**What is used.** The split and its involution are *The Material-Informational Split as a Superselection Structure in Biquaternionic Form*; the distinction between characters and central projections, with its numbers, is *Phases Without a Centre*; the construction, the count and the entropy chain are the general slot's. Nothing of the three is re-derived.

## The Split Is a Grading, Not a Superselection Structure

**The decomposition.** With $\tilde Q^{*}=\pm\tilde Q$ defining the two real four-dimensional subspaces,

$$
\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi},\qquad
\mathbb{B}_{\Psi}\cup\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{*}=\pm\tilde Q\},
$$

and a general element splits as $\tilde Q=\tilde Q_\Psi+\tilde Q_\Phi$: $\mathbb{B}_{\Phi}$ carries the four-vectors, the interval and the configuration data, $\mathbb{B}_{\Psi}$ carries the states, the effects and the observables as the informational readings $iA$ of the material elements (the Hermitian representatives).

**What the split supplies, in the weak sense.**

| property | present here? | what it says |
|---|---|---|
| eigenspace decomposition of an involutive charge | yes | the two summands are the $\pm1$ eigenspaces of the star |
| no operation of the conjugation type mixes the summands | yes | a $*$-automorphism preserves Hermiticity, so it preserves the pair |
| the relative phase between the summands is unobservable | yes | a coherence between a Hermitian and an anti-Hermitian element is not read by any Hermitian observable |

**What it does not supply, and why that is a theorem and not a gap.** Strict superselection requires a central projection: an idempotent $P$ in the centre that acts as $0$ or $1$ in each irreducible representation, so that no observable connects the two ranges. In $\mathbb{B}\cong M_2(\mathbb{C})$ the centre is $\mathbb{C}\mathrm I$ and the only central idempotents are $0$ and $\mathrm I$; there is one irreducible module, $S=\mathbb{C}^2$, so every nonzero element of the algebra acts on the whole of $S$. **No central projection exists, therefore no sector decomposition exists.** The correct word for what this category has is a **grading**: a $\mathbb{Z}_2$ decomposition of the algebra that the observables respect and the states distinguish.

**Why the distinction is load-bearing rather than terminological.** A grading tells you which coherences are unobservable; it does not tell you that the two sides are independent systems. The Generic count depends on the second statement and not the first: the fifteen parameters of a two-qubit state exist because there *is* a product, and a grading supplies no product. This category, where the split is forced rather than chosen, is exactly where the difference shows, and it is the reason the instance cannot borrow the general construction wholesale.

## Why a Trivial Centre Does Not Mean One Sector

**The independence.** $\mathbb{B}$ central simple forbids a decomposition of the algebra by central projections. It does not forbid a theory built on $\mathbb{B}$ from having several phases, because a phase structure is a property of the set of states and the centre is a property of the algebra.

**The two labels.** A phase label in the continuum is a **character** of a commutative algebra; a superselection label would be a **central projection**. The two differ in the one property that matters:

| | central projection | character |
|---|---|---|
| algebraic property | idempotent, $P^{2}=P$ | multiplicative, $\omega(AB)=\omega(A)\omega(B)$ |
| action on an irreducible representation | constant, $0$ or $1$ | not constant |
| what it selects | a subalgebra, hence a sector | a point of the spectrum, hence a phase |
| available in $\mathbb{B}$ | only $0$ and $\mathrm I$ | not applicable: $\mathbb{B}$ is not commutative |

So a trivial centre forbids "sectors" and permits "phases", and the two words are not synonyms.

**The mechanism, and its smallest model.** Take the infinite-volume limit of a commutative algebra of time-translated words, apply the Gelfand transform to read its characters, and Riesz–Markov to decompose a state over them. The limit is subsequential, and its cluster points are the phases: the two limits — volume to infinity, and the symmetry-breaking parameter to zero — do not commute. The smallest model in which that is visible is the mean-field magnet $m=\tanh\big((m+h)/T\big)$ at $T=0.8$, below its critical temperature $1$:

| $h$ | $m$ |
|---|---|
| $10^{-6}$ | $0.7104134091$ |
| $0$ | $0$ |

so the one-sided limits as $h\to0_{\pm}$ are $\pm0.7104118$, and the state at exactly zero field is the symmetric mixture with magnetization zero. **Taking the volume to infinity first and then removing the field gives one of the two pure phases; removing the field first and then taking the volume gives the mixture.** That non-commutation is the phase structure, and it lives entirely in the set of states.

**The correction of scope this forces on the split article.** The grading carries over to the tensor product and the irreducibility does not: the partial star does not descend (Informational Quantum Physics, §*The Antilinear Obstruction*), so a per-subsystem phase label does not exist either. The sentence "the two sectors are superselected" is therefore true of $\mathbb{B}$ in the weak sense and false of $\mathbb{B}\otimes\mathbb{B}$ in every sense.

## What the Three Densities Can Be Entangled With

**The question.** The category carries three species, and the general slot says what two carriers can be entangled with when their joint state is an element of a tensor product. Here the two "sides" of the split are not two factors: they are the two eigenspaces of one algebra's star.

**The answer, in three parts.**

1. **Within $\mathbb{B}_\Psi$ the general construction applies unchanged.** Two informational subsystems compose through the module, the count $3\to15$ holds, and the entropy chain is the one written in the general slot. Nothing in this category changes it.
2. **Between $\mathbb{B}_\Phi$ and $\mathbb{B}_\Psi$ there is no reduced state.** A reduction over the material side would be a partial trace over a factor, and there is no factor: the decomposition is a direct sum of subspaces of one algebra, and the operation that extracts a phase is Gelfand's character, not a trace. So "the entanglement between the material sector and the informational sector" is not a quantity this algebra defines, and any sentence of that form in the older literature is a statement about the classical data and the quantum state, not about two quantum systems.
3. **What replaces it is the phase decomposition.** The material data selects a phase (a character, a point of the spectrum), and within that phase the informational sector is an ordinary qubit system. So the composition rule here is **a direct sum over phases, each factor carrying a tensor power of the module** — not one tensor product over a single algebra. That is the precise sense in which the primordial model's informational structure is "a family of qubit systems indexed by a phase" rather than "one system with two sectors".

**Why this is the honest form of the statement.** It keeps the only part that has a number — the two phases at $\pm0.7104118$ and their symmetric mixture — and it drops the part that has none, the claim to a sector decomposition. A grading with a trivial centre cannot index a superselection sector, and a phase structure can, but only in the limit where a commutative algebra exists to have characters.

## Limits

- **No construction is repeated.** The tensor product, the partial trace, the three obstructions and the entropy chain are the general slot's, and this article cites rather than restates them.
- **The phase structure is imported from a model, not derived from the category.** The mean-field magnet is the smallest demonstration that the limits do not commute; it is not a claim about the primordial vacuum.
- **The infinite-volume limit is subsequential.** The cluster points are the phases; the limit itself need not exist, and nothing here asserts that it does.
- **No claim that the three species are three strata.** The three densities are three carriers in one algebra, and the algebra has one irreducible module.

## Summary

- The material/informational split is a **grading**: the $\pm1$ eigenspaces of the star, respected by the observables, with an unobservable relative phase.
- It is **not** a superselection structure: the centre is $\mathbb{C}\mathrm I$, the only central idempotents are $0$ and $\mathrm I$, and there is one irreducible module.
- A trivial centre forbids central projections and permits phases, because a phase label is a character and not a projection.
- The mechanism has a number: $\pm0.7104118$ at $T=0.8$ for the mean-field magnet, with the symmetric mixture at zero field, and the two orderings of the limits giving different answers.
- Within $\mathbb{B}_\Psi$ the general count and the entropy chain hold; between the two summands there is no reduced state, so the composition is a direct sum over phases and not a tensor product over one algebra.

## Further Reading

- [The Material-Informational Split as a Superselection Structure in Biquaternionic Form](the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities.html). The split, its involution and the factor property.
- [Phases Without a Centre: Extremal States and the Gelfand Decomposition of the Field Algebra](the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities.html). The characters, the two limits and the numbers.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The construction this category instantiates.
- [The Multi-Qubit Boundary: What $\mathbb{B}\otimes\mathbb{B}$ Would Require](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The count that the grading does not supply.
