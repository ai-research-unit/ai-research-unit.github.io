# __The Wightman Axioms: Fields as Distributions, the Spectrum Condition and the Reconstruction__

----> <a href="../articles_physics_simplified/the-wightman-axioms-fields-as-distributions-the-spectrum-condition-and-the-reconstruction_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The gap in the axioms.** The corpus states the axioms of a quantum field theory on the **Euclidean** side, in [The Osterwalder–Schrader Axioms](the-osterwalder-schrader-axioms-in-biquaternionic-form.html): five conditions on the Schwinger functions, a reflection, a proof that reflection positivity is a positive transfer matrix, and a reconstruction. It states no axioms on the **Lorentzian** side, where the theory actually lives. The Euclidean axioms are the ones a lattice computation can check; the Lorentzian ones are the ones the physical theory satisfies, and the statement that the two sets are equivalent is a theorem that the corpus uses and has never written down.

**What this article is.** The Lorentzian axioms — the **Wightman axioms** — in the corpus's chart, their reconstruction, and the correspondence with the neighbouring article's five. It is deliberately a companion and not a duplicate: the five Euclidean axioms, their proof, and their reconstruction are the OS article's and are cited, never restated.

**The four statements**, in the order the article argues them.

- **The $W_n$ are tempered distributions, not functions.** A field at a point does not exist; a field smeared against a test function does. Every axiom is stated for the smeared object, and the corpus's habit of writing $\langle0|\tilde{Ξ}_{\mathrm{fop}}(x)\cdots|0\rangle$ is a shorthand for a distributional pairing that the axiom makes precise.
- **The five axioms, and which one carries the content.** Temperedness, covariance, the spectrum condition, locality, positivity. Four of the five are conditions of smoothness, symmetry or support; **positivity is the one with content**, and it is the one that makes a Hilbert space.
- **The reconstruction turns the $W_n$ into a theory**, and its input is exactly the positivity. The Hilbert space is the completion of the span of smeared field products acting on the vacuum, modulo the null vectors that positivity alone permits.
- **On the Euclidean side this is one operation read twice.** Reflection positivity and the pair (positivity, spectrum) are two faces of one map, and in this chart the map has a name: the conjugation $\flat$, whose fixed and anti-fixed loci are the two sectors.

**What the article's own paragraph is.** The last of the four. Everything else is standard, and the reader is told so at each section head. The corpus's contribution to this subject is one identification — that $\flat$ is simultaneously the Euclidean reflection's value-map and the Lorentzian reality structure — and it is stated once, in §*One Operation, Two Faces*, and not padded.

## The Lorentzian Axioms

**The objects.** For each $n$ there is a **Wightman function**
$$
W_n(x_1,\ldots,x_n)=\Big\langle 0\,\Big|\,\tilde{Ξ}_{\mathrm{fop}}(x_1)\cdots\tilde{Ξ}_{\mathrm{fop}}(x_n)\,\Big|\,0\Big\rangle ,
$$
a module-valued object — a section of $\tilde\Xi^{\otimes n}$, exactly as [The Expectation Value and the Correlation Function](the-expectation-value-and-the-correlation-function-from-the-vacuum-expectation-to-g-n.html) states for $G_n$ — and the two differ only in the ordering: $W_n$ is unordered and $G_n$ is time-ordered. **The distinction is worth making at the outset** because the axioms are stated for the unordered object, and a reader who substitutes the time-ordered one will find that the locality axiom fails.

**W0 — temperedness.** Each $W_n$ is a **tempered distribution**: a continuous linear functional on the Schwartz space of $n$ four-vectors, of finite order. The axiom exists because a field at a point is not an operator: $\tilde{Ξ}_{\mathrm{fop}}(x)$ is an operator-valued distribution, and its product at coincident points is not defined. The smeared field
$$
\tilde{Ξ}_{\mathrm{fop}}(f)=\int d^{4}x\,f(x)\,\tilde{Ξ}_{\mathrm{fop}}(x)
$$
is an operator for every test function $f$, and every statement below is about smeared objects. **The corpus's displays are shorthand for this**, and the shorthand is harmless as long as the coincident-point limits are taken last, which is what the renormalisation of [The Regulator and the Subtraction](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html) is: the short-distance behaviour of the product of two fields at nearly the same point is exactly where the divergence and its local counterterm live.

**W1 — covariance.** There is a strongly continuous unitary representation $U$ of the covering group of the Lorentz group — in this chart the **rotor group**, acting by congruence — under which
$$
U(\Lambda,a)\,\tilde{Ξ}_{\mathrm{fop}}(x)\,U(\Lambda,a)^{-1}=R(\Lambda)^{-1}\,\tilde{Ξ}_{\mathrm{fop}}(\Lambda x+a),
$$
with $R$ the finite-dimensional representation the field carries, and the vacuum is invariant: $U(\Lambda,a)|0\rangle=|0\rangle$. Two features of this axiom are the chart's and not the general theory's.

*The representation is of the covering group*, and the double cover is not a technicality here: an odd field returns with a minus sign under a rotation by $2\pi$, and that minus sign is exactly the one [The Spin–Statistics Theorem](the-spin-statistics-theorem-in-biquaternionic-form.html) uses to prove the theorem. **The covariance axiom contains the spin–statistics sign as a special case**, and the article notes it because a reader who has read the theorem will recognise the sign and a reader who has not will find it here.

*The group is the rotor group.* The Lorentz transformations are the congruences $\tilde Q\mapsto u\tilde Qv^{-1}$ with $\lvert u\rvert=\lvert v\rvert=1$ — [The Grading, Fermion Parity and the Two Sectors](the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form.html) fixes the generators — so the representation $R$ of the axiom is the algebra's own action on the module. The covariance is therefore not an assumption about an abstract group: it is the statement that the $W_n$ are built from the algebra's elements and transform as those elements do.

**W2 — the spectrum condition.** The Fourier transform of each $W_n$ has its support in the closed forward light cone: the joint spectrum of the translation generators lies in $\bar V^{+}$, the momenta are future-directed and non-spacelike, and there is a mass gap or at least a lowest mass. **This is the axiom that makes the theory a theory of particles**: it says the energy is bounded below and that no state carries a spacelike momentum. It is also the axiom that is hardest to check and the one that the Euclidean side encodes in a single inequality, as §*The Correspondence* states.

**W3 — locality.** For $x$ and $y$ spacelike separated,
$$
W_n(\ldots,x,\ldots,y,\ldots)=W_n(\ldots,y,\ldots,x,\ldots),
$$
with a minus sign when both fields are odd. The axiom is **microcausality**: field operators commute at spacelike separation, so no signal travels faster than light, and the statement is about the fields and not about the observables. The corpus has this object under another name — [Stress–Energy, Conservation Laws and the Field Action](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html) and the propagator articles state microcausality as the vanishing of the commutator outside the light cone — and the identification is exact: **the Pauli–Jordan function's support is the axiom's content**, and the propagator article's statement that the commutator vanishes for spacelike separation is W3 in the two-point case.

**W4 — positivity.** For any finite family of test functions $f_1,\ldots,f_m$, each of some arity $n_i$, and any coefficients,
$$
\sum_{\imath,j}\big\langle f_i,\,W_{n_i+n_j}\,f_j\big\rangle\;\ge\;0 .
$$
This is the axiom with content: it says the sesquilinear form that the $W_n$ define on the space of smeared field products is positive semidefinite, and a positive semidefinite form is a Hilbert space's inner product once its null space is quotiented out. **Without W4 the $W_n$ would be a family of numbers satisfying W0–W3 and nothing more** — a formal perturbation series, for instance, satisfies the other four and fails this one, which is the reason the axioms are stated at all.

**The five as a set.** W0 gives the axioms a domain, W1 and W2 give them the kinematics, W3 gives them causality, and W4 gives them a Hilbert space. Read in that order the set looks like four conditions and a conclusion; read the other way it is one condition — W4 — with four statements about *which* form is required to be positive.

## Why Positivity Is the Whole Content

**The test.** Take any family of distributions satisfying W0–W3 and ask whether it is a quantum field theory. The answer is yes exactly when W4 holds, and the reason is the reconstruction: W4 is what allows the quotient by the null space, and the quotient is the Hilbert space.

**What fails without it.** Three examples, each standard and each worth one sentence.

- **A free theory with the wrong sign.** A commutator $[a,a^{\dagger}]=-e_t$ gives a two-point function that satisfies W0–W3 and violates W4 at the second order in the test functions. The corpus's ladders are imported and the sign is part of the import; the scalar ladder's sign is what makes W4 hold for the free scalar.
- **A formal perturbation series.** The perturbative $W_n$ at finite order are distributions satisfying W0–W3, and the series' partial sums do not define a positive form — this is the content of the statement that perturbation theory is asymptotic, and it is why [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html)'s "what the chain does not do" lists a non-perturbative statement as a missing rung.
- **A theory with a negative-norm state.** A gauge theory quantised without ghosts has a longitudinal mode with negative norm, W0–W3 hold, W4 fails, and the fix — the ghost or the Gupta–Blokhintsev condition — is a restriction to a positive subspace. **The corpus's ghost sector is this fix under another name**, and the identification is the reason the ghost count of [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html) is a positivity bookkeeping and not an anomaly.

**The consequence for how axioms are used.** An axiom set is not a definition of a theory; it is a *test* for one. A construction — a lattice limit, a constructive model, an exact solution — is a candidate, and the axioms decide whether it is a theory. **The corpus's own position is that no four-dimensional interacting model has been shown to pass the test**, and [The Osterwalder–Schrader Axioms](the-osterwalder-schrader-axioms-in-biquaternionic-form.html) records the same fact on the Euclidean side. The article states it as the standing of the subject and not as a defect of the corpus.

## The Reconstruction

**The statement.** Let $W_n$ satisfy W0–W4. Then there exist a Hilbert space $\mathcal H$, a strongly continuous unitary representation $U$ of the covering group with an invariant vector $|0\rangle$, and operator-valued distributions $\tilde{Ξ}_{\mathrm{fop}}$ on $\mathcal H$ such that
$$
W_n(x_1,\ldots,x_n)=\Big\langle 0\,\Big|\,\tilde{Ξ}_{\mathrm{fop}}(x_1)\cdots\tilde{Ξ}_{\mathrm{fop}}(x_n)\,\Big|\,0\Big\rangle ,
$$
and the representation is unique up to unitary equivalence. **This is the Wightman reconstruction theorem**, and its content is that the $W_n$ are not merely consistent numbers: they *are* a theory, and the theory is determined by them.

**How the Hilbert space is built, in three steps.** The construction is short enough to state and the article states it because the OS article's reconstruction is the Euclidean analogue and a reader needs to see that the two are the same construction.

*Step one: the pre-Hilbert space.* Let $\mathcal D_0$ be the vector space spanned by formal symbols $\Phi(f_1,\ldots,f_n)|0\rangle$, one for each finite family of test functions. It is not a Hilbert space: it is a vector space with a sesquilinear form.

*Step two: the form is W4.* Define the form on two such symbols by the $W$'s,
$$
\big\langle \Phi(f_1,\ldots,f_m)|0\rangle,\ \Phi(g_1,\ldots,g_n)|0\rangle\big\rangle
= \big\langle f_m\otimes\cdots\otimes f_1,\ W_{m+n}\,g_1\otimes\cdots\otimes g_n\big\rangle ,
$$
which is W4's expression with the order reversed on the first factor. W4 says the form is positive semidefinite.

*Step three: the quotient and the completion.* Quotient $\mathcal D_0$ by the null space and complete in the form's norm. **The quotient is what W4 buys and nothing else buys**: without positivity the null space is not a subspace, the quotient is not defined, and the construction stops at step two. This is the precise sense in which positivity is the whole content.

**What the axioms then give, item by item.** W1's representation passes to the quotient and is unitary there; W2's spectrum condition makes the Hamiltonian bounded below, so the time translation's generator is a self-adjoint operator with a lowest eigenvalue — the vacuum's; W3 makes the fields commute at spacelike separation on the quotient, which is the statement that no observable sees a spacelike signal; and W0's temperedness is what makes the smeared fields' domains stable. **The five axioms are therefore not five independent assumptions but one construction's five requirements**, and the reconstruction is the construction.

**What it does not give.** It does not give the $S$-matrix's existence, since that needs the asymptotic completeness that no axiom supplies; it does not give a dynamics, since the dynamics is in the $W_n$ and the axioms only test them; and it does not give uniqueness of the vacuum, which is the clustering property and is a separate assumption. **The article lists the three because a reader who has followed the reconstruction may expect more of it than it delivers**, and the corpus's own use of the theorem — in the continuum-Yang–Mills assessment — is exactly the first of the three, an existence statement.

## The Correspondence with Osterwalder–Schrader

**The relation.** The Schwinger functions $S_n$ of the Euclidean theory are the $W_n$ continued to imaginary times,
$$
S_n(\tilde R_{H,1},\ldots,\tilde R_{H,n})=W_n\big(x_1=(i r'_{t,1},\vec r_1),\ldots\big),
$$
and the continuation is the Wick rotation of [Interpretation of the Wick Rotation](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html) — the identification $\mathbb{B}_{\Phi}\to\mathbb{B}_{H}$ that the OS article uses and this one does not restate. **The theorem is that the two axiom sets are equivalent under the continuation**, so that a family satisfying one satisfies the other in the rotated chart. The article's contribution to this section is the table, which is a reading of the OS article's own five against the five above and adds nothing to either.

| Lorentzian | Euclidean | what it becomes |
|---|---|---|
| **W0** temperedness | **E0** regularity | the same growth condition, rotated |
| **W1** covariance | **E2** invariance | the same representation, of the Euclidean group |
| analyticity of the tube | **E1** analyticity | the tube is the domain the rotation needs |
| **W2** spectrum + **W4** positivity | **E3** reflection positivity | one inequality on the Euclidean side, two axioms on the Lorentzian |
| clustering | **E4** clustering | the same statement, one vacuum |

**The third row is the theorem's content and the fourth is its surprise.** Analyticity of the tube is not an axiom on the Lorentzian side; it is a consequence of W2 and W4 together, and it is an axiom on the Euclidean side because the Euclidean side has no spectrum condition to derive it from. **And the pair (W2, W4) collapses into the single E3**, which is the statement the OS article makes when it says that reflection positivity "gives the form and the spectrum": the form is W4 and the spectrum is W2, and on the Euclidean side one inequality carries both.

**Why the collapse is not a coincidence.** A reflection positivity inequality is a positivity statement about a form that has been reflected in time; the reflection's transfer matrix has a positive spectrum exactly when the form is positive, and a positive transfer matrix *is* a Hamiltonian bounded below, which is W2. **So the Euclidean axiom is stronger than either Lorentzian axiom alone and equivalent to their conjunction**, and the equivalence is the theorem. The article states it once and does not reprove it, because the OS article's §*Reflection Positivity Is a Positive Transfer Matrix* is the proof.

**What the correspondence buys the corpus.** Two things. First, a lattice computation's result — a family of Schwinger functions — can be quoted as a Lorentzian theory's, and that is what the continuum-Yang–Mills assessment needs. Second, a statement that is hard on one side can be checked on the other: the spectrum condition is a support statement that is awkward to verify directly and easy to encode as an inequality, and clustering is a decay statement that is awkward on the Lorentzian side and natural on the Euclidean. **The correspondence is a change of chart for a hard problem, and the corpus uses it as one.**

## One Operation, Two Faces

**The corpus's paragraph.** Here is the article's own content, and it is one identification.

In the Euclidean chart the reflection's value-map is the **real structure** $\flat=-{}^{*}$: the OS article fixes it as the map that the axiom's reflection carries, and records its action
$$
\flat\tilde Q=\tilde Q\ \text{on }\mathbb{B}_{\Phi},
\qquad
\flat\tilde Q=-\tilde Q\ \text{on }\mathbb{B}_{\Psi},
$$
verified on random elements of each sector. In the Lorentzian chart the same map is the **conjugation** that defines the two sectors: [The Grading, Fermion Parity and the Two Sectors](the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form.html) builds $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ as the fixed and anti-fixed loci of a conjugation, and [The Hermitian GNS Construction](the-hermitian-gns-construction-in-the-biquaternion-framework.html) records what that conjugation does to the form: the sector on which $\flat$ carries a sign is the sector on which the biquaternion norm is indefinite.

**The identification.** Reflection positivity on the Euclidean side and the positivity axiom on the Lorentzian side are **two readings of one operation**, because $\flat$ is one map appearing in both: as the value-map of the reflection, where its sign on $\mathbb{B}_{\Psi}$ is the sign the reflected field acquires, and as the reality structure whose fixed locus is the sector on which the form is definite. **The sign is the same sign in both readings**, and that is the whole of the identification: the Euclidean theorem's reflected quantity and the Lorentzian axiom's positive quantity are built from the same map, so the two positivity statements cannot disagree.

**What the identification is worth, stated without inflation.** It explains why the corpus's two sectors behave as they do under both axiom sets: in the Euclidean chart the material sector's reflection carries no sign and the informational sector's does, and in the Lorentzian chart the material sector's form is the definite one and the informational sector's is not. **A treatment without the algebra would have two unrelated statements here** — a reflection's sign and a form's definiteness — and would have no reason to expect them to be the same statement. The corpus has one map and therefore one statement, and that is a real gain and it is the article's entire deposit.

**What the identification is not.** It is not a proof of either axiom set, and it is not a derivation of reflection positivity from the algebra: $\flat$ is a map, and whether it is *positive* is still an inequality that must be checked. **The article says this in the same paragraph as the identification**, because the temptation to overclaim here is the strongest in the corpus's axiom material: the algebra supplies the map that both positivity statements use, and the statements themselves are analytic facts.

## Where the Corpus's Positivity Lives

**The question the two axiom sets force.** W4 requires a positive semidefinite form, and the corpus has two candidates: the real bilinear form $\langle\tilde Q,\tilde Q_1\rangle=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_1)$, which is the positive-definite Hilbert–Schmidt form, and the biquaternion norm $\langle\cdot\rangle_{\natural}$, which is not positive. **The axioms are satisfied by the first and not by the second**, and this is not a choice: the reconstruction's step two needs a form whose null space is a subspace, and only a positive semidefinite form has one.

**The statement, in the corpus's own terms.** The $W_n$ are positive with respect to the real form, so W4 holds for the real form, and the reconstruction is the reconstruction of the Hilbert space built on it. **The biquaternion norm's indefiniteness is then not a difficulty for the axioms; it is a statement about a different object** — the norm that the corpus uses to extract a mass shell and a sign, and which [The Hermitian GNS Construction](the-hermitian-gns-construction-in-the-biquaternion-framework.html) shows is replaced by a pairing when a state is built from a measure.

**Why the distinction must be stated.** A reader who identifies the two forms will conclude that the corpus's theory fails W4, since the norm is indefinite. It does not: the norm is not the form the axiom uses. **The three forms in play — the real form, the Hermitian form, the norm — must be kept apart in every display**, and the article's rule is the corpus's convention: the plain bracket is the scalar pairing, the subscripted real form is the axiom's, and the norm is the one with the sign. A display that writes $\langle\tilde\Xi,\tilde\Xi\rangle<0$ and calls it a violation of positivity has used the norm where the axiom used the form.

**The sector sign, once more.** With the real form the sectors are orthogonal and each is definite; with the norm one sector is definite and the other is indefinite; and $\flat$ is the map that moves between them. **So the corpus's positivity has a two-sector structure that a generic treatment cannot see**, and it is the same structure that made the free functional factorise at rung 2 of [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html). The article records the coincidence because it is not a coincidence: one orthogonality underlies the factorisation, the reflection's sign, and the definiteness.

## What the Axioms Do Not Do

**No four-dimensional interacting example.** No axiom set supplies one, and the corpus says so on both sides. The axioms are a test that has been passed by free theories, by two- and three-dimensional models, and by no four-dimensional interacting theory.

**No statement about perturbation theory.** The perturbative $W_n$ satisfy W0–W3 and not W4, so the axioms do not certify the corpus's computations; they say what a computation would have to converge to. **This is the sharpest limitation and the one most likely to be misread**: the corpus's chain is perturbative, the axioms are non-perturbative, and the relation between them is the relation between an asymptotic series and the function it approximates.

**No dynamics.** The axioms test a family of $W_n$; they do not produce one. The dynamics is in the $W_n$ and nowhere else, and a reader who expects the reconstruction to supply an equation of motion has misread it: the equation of motion is the Schwinger–Dyson relation of [The Schwinger–Dyson Equations](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html), which is a *property* the $W_n$ have and not a consequence of the axioms.

**No uniqueness of the vacuum.** Clustering is separate, and its failure is what the corpus's phase articles study: an infinite-volume limit that is only subsequential is a limit in which clustering fails along a subsequence. **The article names the connection and does not develop it**, because the phase structure is the corpus's thermal and finite-density material and not the axioms'.

## What Is Established and What Is Interpretation

**Established.** The five Lorentzian axioms in the corpus's chart, with the identification of microcausality with the propagator articles' vanishing commutator and of the covariance's double cover with the spin–statistics sign; the reconstruction's three steps and the precise role of positivity in each; the correspondence table with the Euclidean axioms, including the collapse of the pair (spectrum, positivity) into reflection positivity; the identification of $\flat$ as the one map behind both positivity statements, with its sector signs matching; and the statement that the corpus's positivity is the real form's and not the norm's.

**Standard, transcribed.** The Wightman axioms, the reconstruction theorem, the Osterwalder–Schrader theorem and the equivalence of the two axiom sets, the analyticity of the tube, and the clustering property. The corpus imports all five and the article labels them.

**Interpretation.** The reading of $\flat$'s two roles as one statement, and the reading of the corpus's two-sector positivity as the same orthogonality that factorises the free functional. Both are readings, and the first is the article's contribution.

## Summary

The Lorentzian axioms are five conditions on the unordered vacuum expectations — temperedness, covariance, the spectrum condition, locality, positivity — and only the last has content: it is what makes the smeared field products' form positive semidefinite, and the reconstruction's quotient by the null space is the whole of what it buys. The covariance is of the rotor group's covering, and the double cover's minus sign is the spin–statistics sign; locality is the propagator articles' vanishing commutator; the spectrum condition is what makes the theory a theory of particles. On the Euclidean side the five become the Osterwalder–Schrader five, with analyticity moved from a consequence to an axiom and with the pair (spectrum, positivity) collapsing into the single reflection-positivity inequality — one inequality carrying a form and a spectrum, which is why the Euclidean axioms are the ones a lattice can check. The corpus's one contribution is that the map behind both positivity statements is the same map, the real structure $\flat$, whose sign on the informational sector is simultaneously the reflected field's sign and the norm's indefiniteness there; and the corpus's positivity is the real form's, not the norm's, which is the sentence that keeps its theory from appearing to fail its own axiom.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $W_n$ | the Wightman function, unordered, a tempered distribution |
| $S_n$ | the Schwinger function, $W_n$ at imaginary times |
| W0–W4 | temperedness, covariance, spectrum, locality, positivity |
| E0–E4 | the Euclidean counterparts |
| $\flat=-{}^{*}$ | the real structure: the reflection's value-map and the sectors' conjugation |
| $\bar V^{+}$ | the closed forward light cone, the spectrum condition's support |
| $\mathcal H$ | the reconstructed Hilbert space |

## Further Reading

- [The Osterwalder–Schrader Axioms in Biquaternionic Form](the-osterwalder-schrader-axioms-in-biquaternionic-form.html), the Euclidean companion; its five axioms, its reflection and its transfer-matrix proof are not repeated here.
- [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html), for the continuation the correspondence uses.
- [The Hermitian GNS Construction in the Biquaternion Framework](the-hermitian-gns-construction-in-the-biquaternion-framework.html), for the pairing that replaces the norm's positivity.
- [The Spin–Statistics Theorem in Biquaternionic Form](the-spin-statistics-theorem-in-biquaternionic-form.html), for the $2\pi$ sign the covariance axiom contains.
