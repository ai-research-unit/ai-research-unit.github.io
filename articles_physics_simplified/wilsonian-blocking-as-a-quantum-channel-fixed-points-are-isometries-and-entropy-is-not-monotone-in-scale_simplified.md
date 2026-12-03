# __Wilsonian Blocking as a Quantum Channel: Fixed Points Are Isometries and Entropy Is Not Monotone in Scale (simplified)__

----> <a href="../articles_physics/wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Integrating out a shell of modes is a map on *states*, and it is not the map the corpus already proved a second law about. The Wilsonian step is a partial trace over the modes above the cut followed by a unitary rescaling: completely positive, trace preserving, **not** idempotent, **not** unital. The corpus's entropy law is a statement about *unital* maps, so it does not apply, and entropy is not monotone in the scale direction — it can go either way. What is monotone is the relative entropy, by the data-processing inequality. At a fixed point the step is an isometry, so a fixed-point vacuum carries no entanglement across any cut.

## The Load-Bearing Ideas

### 1. Two kinds of coarse-graining, and only one of them is a conditional expectation

A **conditional expectation** keeps a description and discards a distinction inside it: linear, completely positive, scalar-part preserving, idempotent, unital, with a commutative image. That is the corpus's coarse-graining, and it is the map [the coarse-graining article](../articles_physics/coarse-graining-and-the-biquaternion-entropy-functional.html) proves its second law for.

A **reduction** keeps a subsystem and discards the rest. On a chain of $N$ modes with algebra $\mathbb{B}^{\otimes N}\cong M_{2^{N}}(\mathbb{C})$ it is the partial trace

$$
\tilde{Ϛ}_{<m}=\mathrm{Tr}_{>m}\,\tilde{Ϛ},\qquad
\mathrm{Tr}_{>m}\bigl(\mathrm{I}^{\otimes N}\bigr)=2^{N-m}\,\mathrm{I}^{\otimes m},
$$

normalised so that $\mathrm{Tr}$ is $2\,\mathrm{Sc}$ on one factor. It is completely positive and trace preserving and fails three of the conditional expectation's properties: not idempotent (a second application reduces a different factor), not unital, and not commutative in its image ($M_{2^{m}}(\mathbb{C})$ retains all its non-commuting structure).

### 2. The step, and why unitality is the decisive property

The Wilsonian step at RG time $\ell$ is

$$
Ξ_{\ell}=\mathcal{U}_{\ell}\circ\mathrm{Tr}_{>m},\qquad \ell=\log\frac{\Lambda}{k},
$$

a reduction composed with the unitary of momentum, field and coordinate rescaling. In Kraus form the reduction is a sum of $2^{N-m}$ conjugations, $\mathrm{Tr}_{>m}(\tilde{Ϛ})=\sum_{j=1}^{2^{N-m}}(\mathrm{I}^{\otimes m}\otimes\langle j\rvert)\tilde{Ϛ}(\mathrm{I}^{\otimes m}\otimes\lvert j\rangle)$, so it is completely positive by Choi–Kraus, trace preserving by $\sum_{j}(\mathrm{I}\otimes\lvert j\rangle)(\mathrm{I}\otimes\langle j\rvert)=\mathrm{I}^{\otimes N}$, and of Choi rank $2^{N-m}$ — the dimension of what it discards. Unitality is the one that matters: the reduction multiplies the identity by that same factor and is therefore not unital.

### 3. The corpus's second law does not apply, and the counterexamples run both ways

The proof of the second law begins with the Kadison–Schwarz inequality, which needs $Ξ(e_{t})=e_{t}$. With that premise missing the chain of implications does not begin, and no inequality in the entropy survives in either direction:

| state | $\mathcal{S}$ of the whole | after $\mathrm{Tr}_{>1}$ | $\mathcal{S}$ of the part |
|---|---:|---|---:|
| the singlet $(\lvert00\rangle-\lvert11\rangle)/\sqrt2$ | $0$ | $\tfrac12\mathrm{I}$ | $\log 2=0.6931$ |
| $\lvert0\rangle\langle0\rvert\otimes\tfrac12\mathrm{I}$ | $\log 2=0.6931$ | $\lvert0\rangle\langle0\rvert$ | $0$ |

The second row is the important one: the discarded modes were carrying the *mixedness*, so throwing them away lowers the entropy of what is kept. In the corpus's own vocabulary a non-unital map that lowers entropy is **refrigeration** — it exports entropy to an environment and keeps no ledger — and the discarded shell is exactly that environment.

### 4. What survives: relative entropy, and the corpus's law as its unital special case

The data-processing inequality,

$$
\mathcal{S}\bigl(\tilde{Ϛ}\big\|\tilde{σ}\bigr)\;\ge\;\mathcal{S}\bigl(Ξ(\tilde{Ϛ})\big\|Ξ(\tilde{σ})\bigr),
$$

holds for every completely positive trace-preserving map and needs no unitality and no idempotency. That is the second law along the scale: a single state's entropy is not monotone under the step, and a state's relative entropy against a reference — the fixed point, the vacuum, the state the flow approaches — is. For a unital map against the maximally mixed reference, the relative entropy is minus the entropy, so the corpus's law is the special case of the data-processing inequality in which the map is unital and the reference is fixed. The corpus's law is exact and narrow, which is the right thing for a law to be.

### 5. The fixed point is an isometry, and the diagnostic that follows

At a fixed point $Ξ_{\ell}(\tilde{Ϛ}_{*})=\tilde{Ϛ}_{*}$. A completely positive map carries a pure state to a pure state only if it acts as an isometry on that state's support, so if the fixed-point state is pure the step **is an isometry** on it. The image is the state of the retained modes alone, so purity of the image says the vacuum carries no entanglement across the cut — and this at every cut, since the fixed point is a fixed point at every scale: **the inter-scale entanglement of a fixed-point vacuum vanishes, however strongly the theory is coupled**.

This is not the corpus's definition of a fixed point. That definition is a simultaneous zero of the $\beta_{i}$, and it is a statement about couplings; the isometry is a statement about the state. The two are logically independent, and where they disagree the disagreement is a fact about the theory. The contrapositive is the usable form: if the vacuum is entangled across a cut, the step is not an isometry there, so the flow is non-trivial at that scale — **inter-scale entanglement is a diagnostic of the flow, computed from the state and not from the beta functions.**

### 6. Where the construction stops: the type III algebra

The reduction exists because the algebra is a finite tensor product of matrix algebras with traces and dimensions. The continuum has no such thing: a local algebra of a quantum field theory is a type III factor, with no trace, no density matrix and no partial trace, so there is no state $\tilde{Ϛ}_{<m}$ and no reduction to call a channel. Relative entropy survives (Araki), and so does the data-processing inequality; the entropy half of the article does not. The boundary is the presence of a trace, and the corpus's own finite lattice is on the safe side of it.

### 7. The thermal failure

A KMS state is not pure, so purity preservation — the hypothesis of the isometry — fails at finite temperature. The relative entropy is still monotone and the sharp entropy-free statement is gone. Whether a modular Hamiltonian's flow can supply the isometry that purity supplied is the open question the article ends on; the corpus has the modular machinery and no answer.

### 8. Strong subadditivity survives because relative entropy does

Strong subadditivity, $S(AB)+S(BC)\ge S(B)+S(ABC)$, follows from **monotonicity of $D(\rho\|\sigma)$ under a channel**. The corpus's entropy is **not** monotone in scale; the relative entropy is — so **the inequality survives the coarse-graining even though the second law of the corpus does not**. The two failures are independent.

## What the Article Does Not Claim

- That the framework derives a Wilsonian action, or a fixed-point vacuum to which the isometry theorem could be applied. It has neither, so the theorem is quoted and only its finite-chain form is established here.
- That the mode factorisation is the algebra's. It is the translation-character decomposition, an import.
- That entropy is non-increasing along the scale, or non-decreasing. Both are false, and the two rows of the table are the proof.
- That any of this changes a beta function, a fixed point, or a number. The channel structure is standard; only the vocabulary is the framework's.

## Five-Sentence Summary

The Wilsonian step is a partial trace over a shell of modes composed with a unitary, so it is completely positive and trace preserving, of Choi rank equal to the discarded dimension, and neither idempotent nor unital. The corpus's second law is a statement about unital maps and its premise fails, so entropy can rise or fall along the scale: the singlet reduces from $0$ to $\log 2$ and a pure factor tensored with the maximally mixed state reduces from $\log 2$ to $0$. The monotone that survives is relative entropy, by the data-processing inequality, and the corpus's law is its unital special case. At a fixed point the step leaves the state invariant, so a pure fixed-point state is carried to a pure state, so the step is an isometry and the fixed-point vacuum has no inter-scale entanglement. The construction is exact on a finite chain and stops at the type III algebra of the continuum, where only the relative-entropy half survives, and it fails at finite temperature because a KMS state is not pure.

## One-Sentence Version

Integrating out a shell is a non-unital channel, so entropy is not monotone in scale and only relative entropy is, while at a fixed point the step is an isometry and the vacuum is disentangled across scales.

## What This Simplification Omits

- The full Kraus derivation's bookkeeping, the discussion of the two normalisation conventions for $\mathrm{Tr}$, and the argument that no result depends on which is chosen.
- The brief against reading the corpus's arrow of unitality as an arrow of scale, which the full article gives in the vocabulary of the covariant-channel article.
- The table comparing what exists on a finite chain and in the continuum, and the discussion of the fixed-point definition's independence from the beta functions.
- The four open questions on the modular isometry, the interacting mode factorisation, a computed diagnostic on a four-mode chain, and the two sectors.

Kept: the two kinds of map and the three failed properties; the Kraus form and the rank; the two counterexamples with their numbers; refrigeration; relative entropy as the surviving monotone and the corpus's law as its special case; the purity-preservation derivation of the isometry and the diagnostic; the type III boundary; and the thermal failure as the open end.
