# __Wilsonian Blocking as a Quantum Channel: Fixed Points Are Isometries and Entropy Is Not Monotone in Scale__

----> <a href="../articles_physics_simplified/wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Integrating out a shell of modes is an operation on the **state**, not only on the action. This article takes that reading literally. The Wilsonian step is written as a map on the states of a chain of modes, its properties as a quantum channel are established, and the two statements that follow are compared with the two statements the corpus already makes about coarse-graining.

The comparison is the point, because the corpus has already taken a position and the position is narrower than it looks. [The coarse-graining article](coarse-graining-and-the-biquaternion-entropy-functional.html) defines a coarse-graining as a conditional expectation — completely positive, scalar-part preserving, idempotent, unital — and proves that its entropy never decreases. [The covariant-channel article](covariant-qubit-channels.html) reads the unitality of a channel as the direction of an arrow: unital maps contract the Bloch ball, so purity cannot increase and entropy cannot decrease. Both results are correct, and **neither applies to the Wilsonian step**, because the step is not unital. The second law the corpus prints is a statement about one kind of forgetting, and the renormalization group performs the other kind.

The finding is stated at the outset, in the shape the parents use.

- **What the algebra supplies.** The exact calculus. Complete positivity, the Kraus form, the Choi rank, Stinespring dilation, the partial trace over a factor of $\mathbb{B}^{\otimes N}$, and the monotonicity of relative entropy are all established in the corpus, and every one of them is used below without re-derivation. The step is a map of a shape the corpus already writes: a reduction followed by a unitary.
- **What it does not supply, and what is therefore imported.** The interacting fixed point. The statement that a fixed point's step is an isometry is a theorem about a theory with a scale-invariant vacuum, and the corpus has no action, so no such vacuum. The theorem is quoted from the source and checked here only on the finite chain, where the objects are the corpus's own.
- **The gap, left visible.** The construction is exact on a finite chain of modes and stops there. In the continuum the reduction the article is built on does not exist, because a local algebra of a quantum field theory is a type III factor, which carries no trace and no density matrix — the corpus says so itself, in [the relative-entropy article](the-modular-hamiltonian-and-the-first-law-of-entanglement-in-biquaternionic-form.html). What survives the continuum is relative entropy, and that is the second half of the article.

The article proceeds as follows. The two kinds of coarse-graining are separated and tabulated. The step is written as a completely positive map and its four properties established. The second law of the corpus is shown not to apply, with two states that settle the matter in opposite directions. The monotone that does apply is stated, and the fixed-point theorem is derived from purity preservation rather than quoted as a formula. The boundary of the construction is then located at the type III algebra, and the thermal failure is stated as the open end.

## The Two Kinds of Coarse-Graining

**A conditional expectation keeps a description and discards a distinction within it.** It is a map $Ξ:\mathbb{B}_{\Psi}\to\mathbb{B}_{\Psi}$ that is linear, completely positive, scalar-part preserving, idempotent and unital, and its image is a commutative subalgebra — the algebra of the quantities the description retains. Its canonical case is the fully dephasing map along an axis, whose image is the diameter of the Bloch ball. Everything the coarse-graining article proves is about this map.

**A reduction keeps a subsystem and discards the rest.** On a chain of $N$ modes the algebra is $\mathbb{B}^{\otimes N}\cong M_{2^N}(\mathbb{C})$, a state is a positive element of trace one, and the reduction over the modes above $m$ is the partial trace

$$
\tilde{Ϛ}_{<m} = \mathrm{Tr}_{>m}\,\tilde{Ϛ},
\qquad
\mathrm{Tr}_{>m}\big(\mathrm{I}^{\otimes N}\big) = 2^{N-m}\,\mathrm{I}^{\otimes m},
$$

normalised so that $\mathrm{Tr}$ is $2\,\mathrm{Sc}$ on one factor. This is the map of [the area-law article](the-informational-sector-composition-entanglement-and-entropy.html) and of [the entanglement exercise](../articles_internal/archives/Standard Model Approximations/exercise-entanglement-entropy-and-the-partial-trace.html).

**The two differ in three of the four defining properties**, and the differences are not technical.

| property | conditional expectation | reduction |
|---|---|---|
| completely positive | yes | yes |
| trace preserving | yes | yes |
| idempotent | yes: $Ξ\circΞ=Ξ$ | no: the second application reduces a different factor |
| unital | yes: $Ξ(e_t)=e_t$ | no: $\mathrm{Tr}_{>m}(\mathrm{I}^{\otimes N})=2^{N-m}\mathrm{I}^{\otimes m}$ |
| image | a commutative subalgebra | a full matrix algebra $M_{2^m}(\mathbb{C})$ |

The reduction is the map with the larger image and the weaker structure. It keeps all of the non-commuting content of the surviving modes and throws away the modes themselves; the conditional expectation does the opposite, keeping the modes and making them classical.

## The Step as a Completely Positive Map

**The Wilsonian step.** Integrate out the modes between two scales, then rescale the momenta, the fields and the coordinates so that the retained modes are described in the original units. The first operation is a reduction, the second is a unitary on the retained factor, and the composition is

$$
Ξ_{\ell} = \mathcal{U}_{\ell}\circ\mathrm{Tr}_{>m},
\qquad
\ell = \log\frac{\Lambda}{k},
$$

where $\ell$ is the RG time of [the renormalization-group article](the-renormalization-group-in-biquaternionic-form.html) and increases toward the infrared. The scale is the cut: the modes below $m$ are the retained ones, the modes above are the shell. On a chain the scale is an integer and $\ell$ is not continuous; nothing below depends on that, and the discrete reading is the honest one for the corpus's lattice.

**It is completely positive and trace preserving.** In the Kraus form the reduction is

$$
\mathrm{Tr}_{>m}(\tilde{Ϛ}) = \sum_{j=1}^{2^{N-m}} \big(\mathrm{I}^{\otimes m}\otimes\langle j|\big)\,\tilde{Ϛ}\,\big(\mathrm{I}^{\otimes m}\otimes|j\rangle\big),
$$

a sum of $2^{N-m}$ conjugations, so it is completely positive by the Choi–Kraus theorem; and the normalisation $\sum_j(\mathrm{I}\otimes|j\rangle)(\mathrm{I}\otimes\langle j|)=\mathrm{I}^{\otimes N}$ makes it trace preserving. The composition with the unitary is a composition of two channels, hence a channel. **The Choi rank of the step is $2^{N-m}$**, the number of modes discarded, and that number is the reason the step is irreversible in the sense of [the channels article](quantum-channels-and-the-reversible-irreversible-dichotomy.html): a Kraus rank above one is exactly the loss of invertibility.

**It is not idempotent.** Applying $Ξ_\ell$ twice reduces two different sets of modes, and the composition is the reduction over a larger set followed by two unitaries, which is not the reduction over either. There is no image to which a second application could return, because the image is a state on $m$ modes and the next step needs a state on $N$ modes to reduce.

**It is not unital.** The reduction multiplies the identity by $2^{N-m}$, so the maximally mixed state of the chain is not sent to the maximally mixed state of the retained modes. This is the single property that decides everything below, and it is the one property the corpus's second law presupposes.

**The scalar-part convention is the only place a normalisation enters.** With $\mathrm{Tr}$ read as $2\,\mathrm{Sc}$ on one factor, every statement above is exact; with $\mathrm{Tr}$ read as $\mathrm{Sc}$, the same statements carry a factor $2^{N-m}$ on the identity and the same conclusions. No result depends on which is chosen, and the article uses the trace throughout.

## Why the Second Law of the Corpus Does Not Apply

**The proof of the corpus's second law has one premise.** It runs: a unital completely positive map is a contraction of the Bloch ball by the Kadison–Schwarz inequality; the entropy is a decreasing function of the radius; hence the entropy of the image is not less than the entropy of the state. The first step needs $Ξ(e_t)=e_t$. The reduction does not satisfy it, so the chain of implications does not begin.

**Nor is there a substitute in the same direction.** A reduction can raise the entropy of what it keeps and it can lower it, and the two examples are one number.

| state | $\mathcal{S}$ of the whole | state after $\mathrm{Tr}_{>1}$ | $\mathcal{S}$ of the part |
|---|---:|---|---:|
| the singlet $(\lvert00\rangle-\lvert11\rangle)/\sqrt2$ | $0$ | $\tfrac12\mathrm{I}$ | $\log 2 = 0.6931$ |
| $\lvert0\rangle\langle0\rvert\otimes\tfrac12\mathrm{I}$ | $\log 2 = 0.6931$ | $\lvert0\rangle\langle0\rvert$ | $0$ |

The first row is the one every reader expects: the discarded mode was carrying the correlation, and what remains is maximally mixed. The second row is the one that matters: the discarded mode was carrying the *mixedness*, and what remains is pure. Discarding modes is not an operation that can only lose information, because the information may be in the part that is thrown away.

**The corpus already has the vocabulary for the second row and not for the first.** In the coarse-graining article a non-unital map that lowers the entropy of a state is called **refrigeration**: it exports the entropy to an environment and keeps no ledger of the export. The Wilsonian step is exactly such a map. The modes above the cut are the environment, the entropy they carry is the ledger, and the corpus's own remark that the ledger is the subject of [the Landauer article](landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form.html) and [the demon article](maxwells-demon-and-the-informational-sector-in-biquaternionic-form.html) applies here without modification.

**The moral is a scoping and not a defect.** The two laws are about different forgettings. A conditional expectation forgets a distinction inside a description one has chosen to keep; it cannot lose that description's information, because it never loses the description. A reduction forgets the description itself, and with it the account of where the information went. The corpus proved the first law; this article is about the second map, and the second law for it is not an inequality in entropy.

## Strong Subadditivity Survives Because Relative Entropy Does

**Strong subadditivity is a theorem about the relative entropy, not about the entropy.** For a tripartite state,

$$
S(\rho_{AB})+S(\rho_{BC})\ \ge\ S(\rho_{B})+S(\rho_{ABC}),
$$

and the standard proof derives it from monotonicity of $D(\rho\|\sigma)$ under a completely positive map. **The corpus's entropy is not monotone in scale; the relative entropy is.** So the inequality survives the coarse-graining step even though the second law of the corpus does not, and the two failures are independent.

**This is why the informational sector can carry a non-monotone entropy and still obey the strongest known constraint on correlations.** A non-monotone entropy rules out a thermodynamic reading of the scale flow; it does not license a violation of subadditivity, and the distinction is the one that keeps the sector consistent. **The surviving monotone is also the sharper tool**: monotonicity of the relative entropy gives the data-processing inequality for every channel at once, which a monotone entropy alone would not.

## The Monotone That Survives: Relative Entropy

**The data-processing inequality.** For a completely positive trace-preserving map and any two states,

$$
\mathcal{S}\!\left(\tilde{Ϛ}\big\|\tilde{σ}\right) \;\ge\; \mathcal{S}\!\left(Ξ(\tilde{Ϛ})\big\|Ξ(\tilde{σ})\right),
$$

the statement that no physical process can make two states more distinguishable. It needs no unitality and no idempotency. It holds for the reduction, for the step, and for every channel in the corpus, and it is the content of [the relative-entropy article](the-modular-hamiltonian-and-the-first-law-of-entanglement-in-biquaternionic-form.html).

**This is the second law along the scale, and it is a statement about a pair.** The entropy of a single state is not monotone under the step, as the two rows above show; the *relative* entropy of a state against a reference state is. The reference is the physical input that the naive statement omits. In the Wilsonian setting the reference is the fixed point, or the vacuum, or the state the flow is approaching, and the monotonicity says that the flow cannot make the state more distinguishable from it as the scale is lowered. That is a statement an experiment could in principle test, and it is the only monotone statement available.

**Why the corpus's second law is the special case.** A conditional expectation is unital, and for a unital map the entropy of a state against the maximally mixed reference is the negative of the entropy, so the monotonicity of relative entropy against that one reference becomes the monotonicity of entropy. The corpus's law is the special case of the data-processing inequality in which the reference is fixed and unitality holds. Seen from this article the corpus's law is exact and narrow, which is the right thing for a law to be.

## The Fixed Point: Purity of the Reduced Vacuum

**The statement.** At a fixed point the step leaves the state invariant, $\Xi_\ell(\tilde{Ϛ}_*) = \tilde{Ϛ}_*$. If the state is pure, then a completely positive map sends it to a pure state, and a channel preserves purity on a state if and only if it acts as an isometry on that state's support. So **at a fixed point the Wilsonian step is an isometry on the vacuum**, and its image on the retained modes is pure.

**Read as a statement about entanglement.** The image is the state of the retained modes alone. Purity of that image says the vacuum carries no entanglement across the cut, and this for every cut, because the fixed point is a fixed point at every scale. **The inter-scale entanglement of a fixed-point vacuum vanishes, however strongly the theory is coupled.** That is the content of the imported theorem, and it is a statement about the state rather than about the couplings.

**Why this is not the corpus's definition of a fixed point.** The renormalization-group article defines a fixed point as a simultaneous zero of the beta functions, $\beta_i(g^*)=0$, and classifies directions by the eigenvalues of $\partial\beta_i/\partial g_j$. That is a statement about the couplings. The isometry statement is a statement about the state. The two are logically independent — a flow can have a zero of its beta functions and an entangled vacuum, or a disentangled vacuum and no zero — and where they disagree the disagreement is a fact about the theory, not a defect in either definition.

**The contrapositive is the useful form.** If the vacuum carries entanglement across a cut, the step is not an isometry there, and the flow is non-trivial at that scale. **Inter-scale entanglement is a diagnostic of the flow**, and it is a diagnostic that can be computed without knowing the beta functions. The corpus cannot yet compute it, for want of an interacting vacuum; what it can do is state what would be computed.

**Two things the derivation does not need.** It does not need the beta functions, and it does not need the action beyond the existence of the vacuum. It needs only that the step be a channel and that the fixed-point state be pure. That is why the statement transfers to any setting in which the Wilsonian step is a reduction followed by a unitary, and why it fails in exactly one setting: a state that is not pure.

## Where the Construction Stops: Type III and the Continuum

**The chain is finite, and the finiteness is doing work.** The reduction exists because the algebra is a finite tensor product of matrix algebras, each carrying a trace and each with a well-defined dimension. Remove the lattice and the object disappears: the local algebra of a quantum field theory is a type III factor, which has no trace, no density matrix, and no partial trace, and the corpus records exactly this in the relative-entropy article. There is no state $\tilde{Ϛ}_{<m}$ to write down, so there is no reduction to call a channel.

**What survives is the second half of the argument.** Relative entropy on a type III factor is defined, by the Araki formula, and the data-processing inequality holds for it. So the monotone statement survives the continuum and the entropy statement does not. The article's two halves therefore have different domains of validity, and the boundary between them is the presence of a trace:

| object | finite chain | continuum |
|---|---|---|
| the reduction $\mathrm{Tr}_{>m}$ | exists | does not exist (type III, no trace) |
| entropy of a subsystem | exists | does not exist (no density matrix) |
| relative entropy | exists | exists (Araki) |
| the data-processing inequality | holds | holds |
| the isometry statement | holds | holds, stated in relative entropy |

**This is not a limitation of the framework; it is a limitation of the quantity.** Every treatment of entanglement entropy in quantum field theory meets it, and the standard response is the one the corpus already gives: use relative entropy where the entropy is not defined. The article's contribution is to say that the Wilsonian step inherits exactly this boundary, and that the corpus's own finite lattice is on the safe side of it.

## What the Algebra Supplies and What It Does Not

**Supplied, and used without re-derivation.**

- **The two kinds of map.** The conditional expectation and its four properties are the coarse-graining article's; the partial trace over a factor and its normalisation are the area-law article's; complete positivity, Kraus rank and Stinespring dilation are the channels article's.
- **The monotone.** Monotonicity of relative entropy under every channel is the relative-entropy article's, and it is the only monotone statement in the article that is not quoted from outside.
- **The arrow, in the case where it holds.** Unitality as the direction of the arrow is the covariant-channel article's, and it is what makes the failure of the arrow for the step a statement rather than a gap.
- **The diagnostic's vocabulary.** "Entanglement across a cut" is the area-law article's; the finite chain of modes is the entanglement exercise's.

**Not supplied, and imported.**

- **The step itself.** That integrating out a shell is a reduction followed by a unitary is the standard Wilsonian construction, and the corpus records in the renormalization-group article that its regulator is an input it does not derive.
- **The fixed-point vacuum.** The isometry theorem presupposes a scale-invariant pure state. The corpus has no interacting vacuum, so the theorem is quoted and its finite-chain form is what is established here.
- **The mode factorisation.** That the modes form a tensor product is the translation-character decomposition of [the mode-expansion article](the-mode-expansion-peter-weyl-the-fourier-transform-and-the-character-expansion.html), which is an import at the group level and an assumption at the level of the interacting theory.

**What is interpretation.** Reading the RG scale as the cut of a tensor factor is a choice. The corpus's renormalization-group article makes the scale a central scalar and notes that the flow acts on central coefficients without rotating sectors; this article makes the same scale a place to cut a chain. The two readings are consistent and neither is forced. The claim that the framework "explains" why entropy is not monotone in scale is not made: the failure is a property of the reduction, and the reduction is standard.

## The Thermal State and the Missing Isometry

**The theorem fails at finite temperature, and it fails for one reason.** A thermal state is not pure. The step is still a channel, the relative entropy is still monotone, and the entropy of the retained modes still has no monotonicity; what is lost is the isometry, because purity preservation was the hypothesis. So the sharp statement — the vacuum of a fixed point carries no inter-scale entanglement — has no thermal analogue in the form derived above.

**The corpus is unusually well placed to ask the thermal question.** It owns the KMS condition, the modular Hamiltonian, the thermal circle and the modular flow, and the statement that fails is precisely a statement about a state that a modular Hamiltonian would have to repair. The question the article ends on is therefore well posed and unanswered: **is there a modular Hamiltonian whose flow supplies the isometry that purity supplied, so that a KMS state at a fixed point is still disentangled across scales?** Nothing in the source literature settles it, and the corpus's modular machinery is the natural place to look.

**A weaker statement survives and is worth recording.** The data-processing inequality holds for the KMS state, because it holds for every state. So the flow cannot make a thermal state more distinguishable from the reference it is flowing toward. That is the thermal second law along the scale, and it is exact. What is missing is only the sharp, entropy-free form.

## Open Questions

1. **The modular isometry.** Is there a condition on a KMS state, expressed through its modular Hamiltonian, under which the Wilsonian step is an isometry? The corpus's modular articles supply the objects and not the condition.

2. **The interacting mode factorisation.** Does the tensor-factor structure of the free theory survive in an interacting vacuum, or is the factorisation an artefact of the free lattice? The area-law article's discreteness is a choice, and this article inherits it.

3. **The diagnostic, computed.** Can the inter-scale entanglement of the corpus's own free vacuum be computed on a small chain, and does it vanish where the beta functions vanish? A four-mode chain would settle whether the diagnostic is empty or not.

4. **The relation to the two sectors.** The step is a reduction over modes and says nothing about the material and informational sectors. Whether a reduction can be defined sector by sector, and whether the answer bears on the question of two scales $\Lambda_+\ne\Lambda_-$, is not addressed here.

5. **Empirical content.** As everywhere in the framework, the question is whether any of this distinguishes the framework from standard quantum field theory. The channel structure is standard; the vocabulary is the framework's; the diagnostic is a standard quantity under another name.

## Summary

Integrating out a shell of modes is a map on states. On a chain of $N$ modes with algebra $\mathbb{B}^{\otimes N}\cong M_{2^N}(\mathbb{C})$, the step is a reduction followed by a unitary,

$$
Ξ_{\ell} = \mathcal{U}_{\ell}\circ\mathrm{Tr}_{>m},
\qquad
\mathrm{Tr}_{>m}\big(\mathrm{I}^{\otimes N}\big) = 2^{N-m}\,\mathrm{I}^{\otimes m},
$$

completely positive and trace preserving, with Choi rank $2^{N-m}$. It is neither idempotent nor unital, and it is for that reason a different map from the conditional expectation on which the corpus proved its second law. The second law does not apply: a reduction can raise the entropy of what it keeps — the singlet has $\mathcal{S}=0$ and reduces to $\mathcal{S}=\log 2=0.6931$ — and it can lower it, since $\lvert0\rangle\langle0\rvert\otimes\tfrac12\mathrm{I}$ has $\mathcal{S}=\log 2$ and reduces to $\mathcal{S}=0$. In the corpus's vocabulary the step is refrigeration, exporting entropy to the modes it discards and keeping no ledger.

The monotone that survives is relative entropy, by the data-processing inequality, and it needs no unitality. The corpus's second law is the special case of it in which the map is unital and the reference is the maximally mixed state. At a fixed point the step leaves the state invariant, so a pure fixed-point state is carried to a pure state, so the step is an isometry and **the fixed-point vacuum carries no entanglement across any cut**. That is a statement about the state, logically independent of the beta functions, and its contrapositive is a diagnostic: inter-scale entanglement is what a non-trivial flow looks like from the state's side.

Two boundaries are left visible. The construction is exact on a finite chain and stops at the type III algebra of the continuum, where there is no trace and no reduction — the relative-entropy half survives, the entropy half does not. And the isometry statement fails at finite temperature, because a KMS state is not pure; whether its modular Hamiltonian supplies the missing isometry is the open question the article ends on.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $\mathbb{B}^{\otimes N} \cong M_{2^N}(\mathbb{C})$ | Chain of $N$ modes |
| $\tilde{Ϛ}$ | A state; positive, $\mathrm{Tr}\,\tilde{Ϛ}=1$ |
| $\mathrm{Tr}$ | Trace; $2\,\mathrm{Sc}$ on one factor, $2^N\mathrm{Sc}$ on the chain |
| $\mathrm{Tr}_{>m}$ | Partial trace over the modes above $m$; the reduction |
| $Ξ$ | A state map; $Ξ_\ell$ the Wilsonian step at RG time $\ell$ |
| $\mathcal{U}_\ell$ | The unitary part of the step: momentum, field and coordinate rescaling |
| $\ell = \log(\Lambda/k)$ | RG time; increases toward the infrared |
| $2^{N-m}$ | Dimension of the discarded factor; the Choi rank of the step |
| $\mathcal{S}(\tilde{Ϛ})$ | Entropy, $-\mathrm{Tr}(\tilde{Ϛ}\log\tilde{Ϛ})$ |
| $\mathcal{S}(\tilde{Ϛ}\|\tilde{σ})$ | Relative entropy; monotone under every channel |
| $\log 2 = 0.6931$ | The one number in the two examples |
| KMS | Kubo–Martin–Schwinger condition; the thermal state is not pure |

## Further Reading

- J. Cardy, *Scaling and Renormalization in Statistical Physics* (Cambridge, 1996), for the blocking transformation as a map on configurations and for the Kadanoff picture the title uses.
- K. G. Wilson and J. Kogut, "The renormalization group and the $\epsilon$ expansion," *Physics Reports* **12** (1974) 75–199, for the mode-shell step in the form transcribed here.
- M. B. Hastings, "An area law for one-dimensional quantum systems," *Journal of Statistical Mechanics* (2007) P08024, for the entanglement reading of a blocking step and the bond-dimension bound.
- M. Ohya and D. Petz, *Quantum Entropy and Its Use* (Springer, 1993), for the data-processing inequality, the monotonicity of relative entropy, and the role of unitality.
- D. Petz, "Monotonicity of quantum relative entropy revisited," *Reviews in Mathematical Physics* **15** (2003) 79–91, for the precise statement of the monotone used above.
- E. Witten, "Notes on some entanglement properties of quantum field theory," *Reviews of Modern Physics* **90** (2018) 045003, for the type III obstruction to a subsystem entropy in the continuum and for relative entropy as the replacement.
- R. Haag, *Local Quantum Physics* (Springer, 1996), for the local algebras and the absence of a trace.
- Companion articles: [Coarse-Graining and the Biquaternion Entropy Functional](coarse-graining-and-the-biquaternion-entropy-functional.html); [Quantum Channels and the Reversible/Irreversible Dichotomy](quantum-channels-and-the-reversible-irreversible-dichotomy.html); [Covariant Qubit Channels](covariant-qubit-channels.html); [Relative Entropy and the Biquaternion Framework](the-modular-hamiltonian-and-the-first-law-of-entanglement-in-biquaternionic-form.html); [The Area Law of Entanglement Entropy in Biquaternionic Form](the-informational-sector-composition-entanglement-and-entropy.html); [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html); [The KMS Condition and the Biquaternion Framework](the-kms-condition-and-the-biquaternion-framework.html).
