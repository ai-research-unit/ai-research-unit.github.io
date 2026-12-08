# __Audit Action: Is the General Category General?__

> **Superseded in part, 2026-12-01.** The category has been restructured: it now reads **74 articles in seven
> sections** before the migration's new articles and **83 in twelve** as it now stands — the counts below, *69* and
> *6 + 9 + 4 + 20 + 2 + 24 + 4*, describe the menu as it stood when this audit was written and are kept as the
> record of what was audited. The numbering (1–69) is the stable identifier of every row and is **not**
> renumbered; a row's number now identifies its article and not its position. The layout the audit's verdicts
> refer to, section by section, is in `migration-QFT.md` §1 and §3. The articles the audit's findings asked for
> exist now: F2 is answered by the generating-functional article (second pass) and F4 by *The Regulator and the
> Subtraction* (third pass), with N1, N4, N5 and N6 beside them. The section counts in the body are still the April
> ones and are not updated.

> **Two numberings, and this audit's is the one that stays.** The rows below are numbered 1–69 and the number is
> the article's identifier, not its position. The chain packs' "eleven rows" is a different list: the census's
> eleven written structures at $M_{\mathrm{VR}}$, which P3 and S4 call *the counterterm's span*. A reader who
> meets "eleven" in a pack should not look it up here, and a reader who meets "row 27" here should not look for
> it in a pack. The packs add no row to this audit and renumber none; the four P articles and the five S articles
> are the chain the census feeds, and the audit's rows remain the articles that make the census.

*Status of this file.* **Review, applied, re-audited, then patched — §9 is the record of the editorial pass, §10
is the second pass over the category as it stands, and §10.7 is the record of the four patches §10.4 recommended.** No article was modified at the time of writing; the actions of
§§4–5 were executed afterwards, one row at a time, and §9 states which row was executed as recommended, which was
executed differently and why. **The first pass audited 68 articles and its numbering is kept as the stable
identifier of every row** (1–68, with the rung dictionary appended as 69). The second pass re-reads all **69**
articles of the category in its current state — the seven sections now read 6 + 9 + 4 + 20 + 2 + 24 + 4 — applies
the same substitution test, and reports in §10 what changed, what is still not general, and the suggestions that
follow. **The answer to the category's question is in §10.6, in one paragraph.** Every verdict is
read from an article's scope sentence and from the carrier symbols in its displayed results; every quotation is
cited by file and line. The audit does not check numerical correctness — the referee audits do that — and it does
not re-derive the physics. It checks one thing: **whether a result that the category presents as general is
actually readable at every rung.**

*What the file is for.* It states the test and applies it **twice**: once to the 68 articles of the first pass
(§§3–5, whose actions §9 records as executed) and once to the 69 of the menu as it now reads (§10). The first pass
named eight articles needing an action beyond a scope sentence — three rewrites, three moves, two record updates —
and eight needing a scope sentence; the pass executed the rewrites, converted two of the three moves into banners,
performed the third, and repaired the records. It also proposed the rung dictionary, the one new piece of apparatus
that would stop the scalar default from returning; **the dictionary exists, and §10.3 F1 is the first defect it
caught.**

*The reader's contract, in five lines.*

1. **The test is substitution, not intention.** A result is general when it still parses after the carrier is
   replaced by a Proca field and by an $\mathrm{SU}(4)$ matrix field. An author's intention to be general is not
   evidence.
2. **An example is not a failure; a general slot filled by an example is.** A general article may work the
   scalar case, provided the slot is not the one the category presents as general. The defect is the *slot*, not
   the example and not the labelling.
3. **Conditional generality is acceptable.** A tool that applies to every gauge connection, every spin-carrying
   fluid, or every theory in two dimensions is general over a declared class. The condition must be in the first
   paragraph and in the section title.
4. **A move is preferred to a rewrite when the article is an instance by nature.** A one-rung model is not made
   general by adding a paragraph; it is made honest by living in its rung's band.
5. **The audit edits nothing.** It names the file, the line, the verdict and the action, so that a later pass can
   execute one row at a time.

## 1. The Claim Under Test

The category's menu states its own contract in three places, and the audit takes those three sentences as the
standard.

- **The chain is carrier-independent.** `physics.md:554`: *"The chain is stated at no particular group so that it
  specialises to the $\mathrm{SU}(4)$ instance below and not away from it."*
- **The thermal closure is stated once and instanced per band.** `physics.md:695`: *"the closure of a fluid into a
  substance, stated once and applied in each band's fluid slot."* And `physics.md:707`: *"The band's slot follows
  its fluid slot and carries the instance."*
- **The quantum continuation carries no carrier of its own.** `physics.md:545`: *"It carries no carrier of its
  own; the six canonical quantisations sit in the band of the field each one quantises."*

The five rungs are fixed by *Five Steps from a Lagrangian to Fluid Equations*, whose five-by-five matrix is the
category's gold standard:

| rung | field | action order | polar word | fluid output |
|---|---|---|---|---|
| Schrödinger | central scalar, first order | 1 | $\varrho e^{i\theta}\varepsilon_{\mathrm{wrd}} e_t$ | Euler with the quantum force |
| Klein–Gordon | central scalar | 2 | $\varrho e^{i\theta}\varepsilon_{\mathrm{wrd}} e_t$ | Euler with $\gamma^{-1}$ |
| Dirac | spinor module | 1 | $\varrho e^{i\theta}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | the spin fluid's acceleration |
| Proca | vector | 2 | $\varepsilon_{\mathrm{wrd}} i\varrho\tilde U_{\Psi,\mathrm b}$ | Euler, projected |
| $\mathrm{SU}(4)$ | matrix | 2 | $U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ | the momentum balance |

The matrix's source is `articles_physics/five-steps-from-a-lagrangian-to-fluid-equations.md:171-183`. Read down a
column, it is one rung's derivation; read across a row, it is one step at five rungs. **A general article in this
category should be readable as a row of that matrix.** That is the test.

## 2. The Verdict Scale

| code | meaning | what it looks like | action |
|---|---|---|---|
| **U** | universal | no carrier in the stated result; examples are labelled | none |
| **U1** | universal with one worked carrier | the general statement is carrier-free, but the only computed case is scalar, spinor or electromagnetic | add a scope sentence and a pointer to the other rungs |
| **C** | conditional, declared | general over a named class: gauge connections, spin-carrying fluids, one-mode truncations, two dimensions | keep; ensure the condition is in the first paragraph |
| **S** | scalar-bound | a general slot whose working object is the central scalar (or its non-relativistic reduction), while the category presents the slot as general and downstream general articles use it. The article may say so; the defect is the slot, not the concealment | rewrite in place, or move and write a new general article |
| **I** | instance | one rung or one model by design; it says so | move to the rung's band, or label the section as an instance section |
| **R** | record | a status, ledger or index article; not a step of the chain | move internal, or update to the current section |
| **X** | cross-cutting | an essay, prohibition or external programme; not a step | keep; place in *Other aspects* if it is not a step |
| **A** | apparatus | a table or a dictionary that states what the other articles' symbols mean; it derives nothing and asserts nothing of its own | keep; it is the category's reference, not a step |

**A is new in the second pass**, and it has one member: the rung dictionary. It is a code and not an honour —
an apparatus article that began to make claims would fall under **S** like any other.

The audit is deliberately asymmetric: **C is not a defect, and U1 is not a defect.** The category needs
conditional tools, and every general article needs a first worked case. The defects are **S** (a carrier-specific
construction in a general slot), **I** (an instance presented in a general section) and **R** (a record presented
as a step).

## 3. The Verdict Table

*First pass, 68 articles, before any edit. The numbers here are the stable identifiers every later section uses;
the verdicts are the ones the articles carried when the table was made, and §10.2 is the same table re-derived
after the pass.*

The table is the audit's body. The section headings are the menu's seven sections. The evidence column quotes the
carrier sentence or names the condition; `—` means the stated result contains no carrier.

### 3.1 The Lagrangian (5 articles)

| # | article | verdict | evidence | action |
|---|---|---|---|---|
| 1 | *The Invariant Density* | **U** | the three requirements — cyclicity, reality, positivity — are pairing-level; the $2\times2$ trace and the element pairing are one functional; the trace at the matrix rung is stated | — |
| 2 | *The Relativistic Particle and the Stationary-Action Principle* | **U** | the scope is relativistic, and the general element gives four coupled equations (`:111`); the non-relativistic action is explicitly elsewhere | — |
| 3 | *Hamiltonian Field Theory* | **S** | `hamiltonian-field-theory-in-biquaternionic-form.md:5`: *"for the field the corpus actually uses — the central scalar field of the Klein–Gordon articles"*; the regular Legendre transform is true only for the scalar; the Dirac and Maxwell constraints are named as the contrast, but their Hamiltonians are not constructed | **rewrite** (§4.1) |
| 4 | *The Inverse Problem: Helmholtz's Conditions* | **U** | the criterion is a property of the equation, not of the carrier; the damped oscillator is an example | — |
| 5 | *The Dirac–Bergmann Algorithm* | **U** | the count $N_{\mathrm{dof}}=(N_{\mathrm{phase}}-2f-s)/2$ is tabulated for the scalar, Maxwell, Proca, Dirac and primordial rungs; Proca's mass converts a first-class pair into a second-class one | — |

### 3.2 From the Action to the Field Equation (9 articles)

| # | article | verdict | evidence | action |
|---|---|---|---|---|
| 6 | *Noether's Theorem* | **U1** | the theorem is general; the worked cases are the central phase, the Dirac field and Maxwell; Proca and the matrix trace current are not worked | add a five-rung pointer row |
| 7 | *Stress–Energy, Conservation Laws and the Field Action* | **U1** | the canonical tensor is general; the worked cases are the scalar and the electromagnetic field | add a pointer table to the spinor, Proca and matrix tensors |
| 8 | *Belinfante–Rosenfeld* | **U** | the antisymmetric part is the divergence of the spin density; the spin fluid is named as the class that keeps it | — |
| 9 | *The Minimal Coupling* | **C** | condition: a global phase symmetry. The article makes it local; it does not claim a gauge symmetry where none exists | keep; the condition is stated |
| 10 | *The Covariant Derivative and Connection* | **C** | condition: a local symmetry | keep |
| 11 | *Connection Curvature and the Bianchi Identity* | **C** | condition: a connection | keep |
| 12 | *Non-Abelian Connections* | **C** | condition: a non-abelian local symmetry | keep |
| 13 | *The Yang–Mills Equation* | **C** | condition: a connection; the trace pairing is chosen for cyclicity | keep |
| 14 | *Particle Spins: Three Carriers* | **U** | the three carriers are the algebra's vector part, ideal and centre — not three rungs; the classification is algebra-level | — |

### 3.3 From the Field Equation to the Fluid (4 articles)

| # | article | verdict | evidence | action |
|---|---|---|---|---|
| 15 | *Criterion for a Fluid Equation* | **U** | the test is one polar coordinate's Euler–Lagrange equation; the count and the rank condition are stated for the five rungs | — |
| 16 | *Five Steps from a Lagrangian to Fluid Equations* | **U** | the five-by-five matrix is explicit; the scalar, spinor, vector and matrix columns are all filled | — |
| 17 | *The Spare Derivative in the Polar Chart* | **U** | the manufacturing is a differentiation, a projection or an algebraic derivative, according to the rung | — |
| 18 | *Base-Valued versus Internal Flow Velocity* | **U** | the discriminator is where the velocity lives, not the group; all five rungs are sorted | — |

### 3.4 From the Fluid Equations to Thermodynamics Equations (20 articles)

| # | article | verdict | evidence | action |
|---|---|---|---|---|
| 19 | *The Partition Function* | **U** | the Hermitian Hamiltonian and the scalar-part trace are algebra-level; the non-Hermitian extension is a stated boundary | — |
| 20 | *The Free-Energy Functional* | **U1** | the Legendre transform is general; the order parameter is the scalar amplitude $\varrho$, `the-free-energy-functional-at-finite-temperature.md:33` | add a sentence for a matrix order parameter and a pointer to the matrix effective potential |
| 21 | *Quantum Thermodynamics* | **U** | the Gibbs state and the functionals are stated for a density operator; the two-level case is the algebra's finite model | — |
| 22 | *The Matsubara Thermal Formalism* | **U** | the construction lives in the material sector and does not depend on the field's spin | — |
| 23 | *Equilibrium Partition Function in a Moving Frame* | **U** | the boost is a change of frame; the rest-frame article is the special case | — |
| 24 | *The Schwinger–Keldysh Formalism* | **U** | the closed-time-path contour and the doubled field are carrier-free | — |
| 25 | *The Discrete Lattice and the Thermal Circle* | **X** | a comparison of two discreteness disciplines, not a step of the closure | keep; optional move to *Other aspects* |
| 26 | *The Wigner Function* | **S** | `the-wigner-function-in-biquaternionic-form.md:24`: *"For a complex-valued field $\Xi$ on $\mathbb{R}^{3}$ — the central case of the corpus's field, in which the vector part is zero"*; the spin and matrix Wigner objects are not defined | **rewrite** (§4.3) |
| 27 | *Relativistic Wigner Function and Quantum Kinetics* | **S** | `relativistic-wigner-function-and-quantum-kinetics.md:17`: *"the Hamiltonian of the scalar field's non-relativistic reduction"*; the title says relativistic, the body is the non-relativistic scalar expansion | **retitle and move**, or rewrite the relativistic case (§4.3) |
| 28 | *The Local Thermal State of a Fluid* | **C** | the article is honest: `the-local-thermal-state-of-a-fluid.md:224` says the triple is complete *"for a one-component fluid"* and *"a fluid with several conserved charges needs one density per charge"*; the condition is one-component | keep; the section needs the rung dictionary (§4.2) |
| 29 | *The Chemical Potential Is the Phase's Frequency* | **U1** | the identification is general for a single central phase; the claim that the state has three independent fields is the one-component count (`the-chemical-potential-is-the-phases-frequency.md:5`) | add the multi-component scope; the matrix rung has several potentials |
| 30 | *The Equation of State* | **C** | `the-equation-of-state-in-biquaternion-form.md:31`: *"For a one-component fluid the pair $(\rho_{\mathrm{num}},\beta)$ specifies the state"*; the condition is declared | keep; add the multi-component pointer |
| 31 | *The Local Entropy Current* | **U** | the current is a fluid current; the Hermiticity declaration is carrier-free | — |
| 32 | *Covariant Local Equilibrium and Tolman Temperature* | **U** | a transcription of the rigidity condition; the velocity is an element with a low index | — |
| 33 | *The Closed-Time-Path Action* | **U** | the doubled field and the influence functional are carrier-free | — |
| 34 | *Causal Dissipative Fluid Physics* | **U** | Israel–Stewart is a general fluid theory; the article says it is a transcription | — |
| 35 | *Spin Fluid Physics* | **C** | condition: a fluid whose elements carry spin; the spin element is the rotor's, i.e. the spin-half carrier (`:22`) | keep; add a sentence that the Proca spin is a separate representation |
| 36 | *Spin Conservation and the Frenkel Condition* | **C** | the derivation is the Dirac rotor's equation; the article says it does not supply the spin's value or gyromagnetic ratio | keep with a banner, or move to the spin-half band with a cross-link |
| 37 | *The Two-Fluid Model* | **I** | the model is the scalar condensate: *"The polar form of The Klein–Gordon Equation ... describes a state with one flow and one rotor"* (`:17`); *"There is one field $\tilde\Xi$"* (`:39`) | **move** to the KG band or the non-relativistic/condensed-matter category; if kept, retitle as the scalar condensate |
| 38 | *The Thermodynamics of a Quantum Fluid: Status* | **R** | `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.md:3`: *"The category this article audits is dissolved"*; `:16`: *"four of its twenty-two articles"*; the current section has 20 | **move internal or update** (§4.6) |

### 3.5 From the Fluid to the Force (2 articles)

| # | article | verdict | evidence | action |
|---|---|---|---|---|
| 39 | *Differentiating a First-Order Transport Law* | **U** | the three kinds of term are a property of a divergence equation; the scope is stated in the first paragraph | — |
| 40 | *A Matrix-Valued Charge Cannot Be Contracted* | **I** | `a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead.md:5`: *"the corpus's matrix rung does neither"*; `:13`: *"it is the one that carries the matrix-valued case"* | **move** to *Biquaternion Universe Primordial Model* beside *The Primordial Force Law and the Two Wong Terms*, or rename the section as the general block and its matrix instance (§4.5) |

### 3.6 From the Field Equation to the Quantum Field (25 articles)

| # | article | verdict | evidence | action |
|---|---|---|---|---|
| 41 | *The Lagrangian and the Second Quantisation* | **C** | condition: the relativistic one-particle actions; the article names Klein–Gordon, Dirac and Proca, and the connections; the matrix and Schrödinger actions are not in the route table | add a matrix/Schrödinger row, or declare the bridge's scope to the relativistic field bands |
| 42 | *The Quantisation Hub* | **R** | `the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.md:13` puts the renormalization group in *From the Action to the Field Equation*; the menu moved it to *The Euclidean Reading, the Anomaly and the Index* | **update** the cross-reference; add a sentence that the section has 25 articles and the sixteen are the import list |
| 43 | *The Biquaternion Vacuum* | **U** | the minimal idempotent is algebra-level | — |
| 44 | *Fock Space and Creation/Annihilation Operators* | **C** | the algebra hosts exactly one fermionic mode; the article states this as a capacity count, not a carrier choice | keep; the condition is the finite algebra, not a field |
| 45 | *The Grading and Fermion Parity* | **U** | the grading is an inner automorphism of the algebra | — |
| 46 | *The Superalgebra Reading* | **U** | the graded commutator and the odd extension are algebra-level | — |
| 47 | *The Hermitian GNS Construction* | **U** | the state, the GNS data and the Hermitian pairing are algebra-level | — |
| 48 | *Bogoliubov Transformations* | **U** | the one-mode transformation is inside the algebra; the many-mode case is stated as the coset | — |
| 49 | *The Reeh–Schlieder Theorem* | **U** | the theorem is standard; the finite algebra realizes the cyclic half and the separating half only for faithful states, and the article says so | — |
| 50 | *The Wick Theorem* | **U1** | the exact identity is for a single fermionic mode; the standard theorem is transcribed | add the one-mode scope sentence |
| 51 | *The Functional Integral* | **U1** | the quadratic action is general; the sector factorization is proved for a *central* kinetic operator; the worked free case is scalar | add a sentence for the non-central (Proca, matrix) kinetic operator |
| 52 | *The Functional Determinant* | **U** | the determinant is of a module operator; the scalar and fermionic cases are worked | — |
| 53 | *The Generating Functional and the Effective Action* | **U** | the Legendre transform and the loop expansion are carrier-free | — |
| 54 | *Schwinger–Dyson and Ward–Takahashi* | **U** | the total-derivative argument is general; the scalar, spinor and connection cases are stated | — |
| 55 | *The S-Matrix* | **C** | `the-s-matrix-in-biquaternionic-form.md:17`: *"Conditional on the one-mode identification of the Fock article"*; the field S-matrix is outside $\mathbb{B}$ | keep; add a first-paragraph scope sentence |
| 56 | *The LSZ Reduction Formula* | **U1** | the scalar and spin cases are worked; the matrix amputation is not | add a sentence for the matrix action |
| 57 | *The Spin–Statistics Theorem* | **U1** | the theorem is general; the algebra's contribution is the one-mode fermionic realization, and the gap is stated | add a scope sentence |
| 58 | *Bosonization* | **I** | `bosonization-in-two-dimensions-in-biquaternionic-form.md:5`: *"fermions in two spacetime dimensions"*; `:15`: *"The two-dimensional arena is a restriction"*; it is outside the hub's sixteen | **move** to *Other aspects* or a special-topics list; if kept, retitle with *in Two Dimensions* and put it after the general objects (§4.4) |
| 59 | *The Renormalization Group* | **U** | the flow is a property of the measure; the scalar quartic and the non-abelian coupling are worked as examples | — |
| 60 | *Interpretation of the Wick Rotation* | **U** | the change of real slice is a property of the algebra | — |
| 61 | *The Conformal Anomaly* | **U** | the anomaly is a property of the determinant; the coefficient counts the fibre | — |
| 62 | *The Index Theorem* | **U** | the index density is the framework's invariant; the abelian and non-abelian cases are worked | — |
| 63 | *BRST Symmetry* | **C** | condition: a connection with a redundancy; the massive Proca case is the control with no ghost sector | keep |
| 64 | *The Connection Path Integral* | **C** | condition: a connection; the article says it specializes the functional integral | keep |
| 65 | *Redundancy and the Information in the Orbit* | **C** | condition: a connection | keep |

### 3.7 Other aspects (3 articles)

| # | article | verdict | evidence | action |
|---|---|---|---|---|
| 66 | *The Spectral Triple of the Biquaternion Algebra* | **X** | an external programme — non-commutative geometry — not a step of the chain | keep |
| 67 | *The Three Scales: $c$, $\frac{1}{2\pi}$ and $k_B$* | **X** | a cross-cutting essay on the shape of the chain | keep |
| 68 | *Ostrogradsky, or Why No Rung Goes Past Two Derivatives* | **X** | a prohibition the chain obeys, not a step | keep |

### 3.8 The distribution

| verdict | count | articles |
|---|---:|---|
| **U** | 33 | 1, 2, 4, 5, 8, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 31, 32, 33, 34, 39, 43, 45, 46, 47, 48, 49, 52, 53, 54, 59, 60, 61, 62 |
| **U1** | 8 | 6, 7, 20, 29, 50, 51, 56, 57 |
| **C** | 15 | 9, 10, 11, 12, 13, 28, 30, 35, 36, 41, 44, 55, 63, 64, 65 |
| **S** | 3 | 3, 26, 27 |
| **I** | 3 | 37, 40, 58 |
| **R** | 2 | 38, 42 |
| **X** | 4 | 25, 66, 67, 68 |

**Fifty-two articles need no change.** Fifteen are correctly conditional and four are cross-cutting. Eight need
a scope sentence or a pointer. **Eight need an action beyond a scope sentence**: three rewrites (the scalar-bound
articles), three moves (the instances), and two record updates (the ledger and the hub).

## 4. The Findings

### 4.1 The load-bearing scalar: *Hamiltonian Field Theory*

This is the audit's first finding because it is the only one where a carrier restriction propagates into three
later sections.

**The evidence.** The article opens by restricting itself:

> *"This article performs that transcription for the field the corpus actually uses — the central scalar field of
> the Klein–Gordon articles."* — `hamiltonian-field-theory-in-biquaternionic-form.md:5`

The article is not hiding its scope: line 5 states it, and the contrast with the Dirac and Maxwell constraints
is explicit. The defect is the slot, not the honesty. The menu gives this article to three general sections, and
the article's title is *Hamiltonian Field Theory*, not *The Scalar Hamiltonian*; a reader who arrives from the
menu has no reason to expect the scalar restriction.

The restriction is not a passing choice. The conjugate momentum is $\pi=(\partial\xi/\partial r'_t)^{*}$; the
Legendre transform is *"regular"*; the phase space is the full space of pairs $(\xi,\pi)$; the density is the
Hermitian form of a central scalar; the bracket is the bracket of two complex numbers at each point; the sector
split is the split of one central complex scalar into two real scalars. Every displayed result is the scalar
case. The article knows the others exist — it names the Dirac second-class constraint and the Maxwell
first-class constraints — but it does not construct their Hamiltonians, and it says the interesting brackets lie
beyond the scalar case.

**Why it matters.** The menu says three later sections take this article as given:

> *"gives the conjugate momentum, the regularity of the Legendre transform and the field Poisson bracket, which
> three later sections take as given — the thermal state, the promotion's postulate and the fluid's energy — and
> which none of them derives."* — `physics.md:584`

If the article is the scalar case, then those three sections inherit the scalar case. The thermal state's
"density and flow" are the scalar's; the promotion's postulate is the scalar's canonical bracket; the fluid's
energy is the scalar's $T_{00}$. The category's claim that the chain specialises to $\mathrm{SU}(4)$ cannot be
sustained at this slot.

**The substitution test.** Replace the scalar by a Proca field. The conjugate momentum is constrained: the
Lorenz condition is a second-class constraint, the Legendre transform is not regular, and the Dirac bracket is
required. Replace it by the $\mathrm{SU}(4)$ matrix field. The momentum is matrix-valued; the Legendre transform
is on a matrix; the bracket is on a non-commutative algebra; the "sum of three squares" is a trace. The article's
central claim — *"the Legendre transform is regular"* — is false at both rungs. It is true only at the scalar
rung, and the article does not say "at the scalar rung" in the result; it says it in the scope sentence, and then
the result is used generally.

**Action: rewrite in place.** The rewrite is not a new article. It adds a generic section before the scalar
work:

1. **The Legendre transform on a module.** Define the conjugate momentum as the variational derivative of the
   density with respect to the velocity field, for a field valued in a module over $\mathbb{B}$. State that the
   transform is regular iff the Hessian is non-degenerate on the module.
2. **The regularity table.** Scalar: regular. Proca: singular; the Lorenz condition is second class; the Dirac
   bracket. Dirac: singular; the first-order structure gives a second-class pair. Connection: singular; the Gauss
   law is first class. $\mathrm{SU}(4)$: the Hessian on the matrix module; the constraint count.
3. **The bracket on functionals of an element.** The scalar bracket is the first column; the matrix bracket is
   the commutator; the Proca bracket is the Dirac bracket on the constrained surface.
4. **Keep the scalar sections as the worked instance**, with a one-line label: *"the scalar column of the table."*

The rewrite preserves every existing display; it changes the article's claim from "this is the Hamiltonian
formalism" to "this is the Hamiltonian formalism, and the scalar is its first column." The alternative — move the
article to the Klein–Gordon band and write a new general article — is more expensive and splits a slot the menu
says is load-bearing. **Rewrite is the recommendation.**

### 4.2 The thermal closure is one-component

This is the audit's systemic finding. The one-component articles are honest about it; the section's promise is
not.

**The evidence.** *The Local Thermal State* states the limitation explicitly:

> *"That the triple is the complete local state ... is true of a one-component fluid in local equilibrium and it
> is not a theorem about every fluid; a fluid with several conserved charges needs one density per charge, and
> the article says so rather than generalising."* — `the-local-thermal-state-of-a-fluid.md:224`

The density is defined through the scalar polar form:

> *"The polar form of the scalar field gives the density as the coefficient of the temporal slot of the
> current."* — `the-local-thermal-state-of-a-fluid.md:25`

*The Chemical Potential* inherits the count:

> *"The chemical potential is not an independent datum, which is why the local thermal state has three
> independent fields and not four."* — `the-chemical-potential-is-the-phases-frequency.md:5`

*The Equation of State* states the one-component condition:

> *"For a one-component fluid the pair $(\rho_{\mathrm{num}},\beta)$ specifies the state."* —
> `the-equation-of-state-in-biquaternion-form.md:31`

**Why it matters.** The category's thermal section is supposed to be *"stated once and applied in each band's
fluid slot"* (`physics.md:695`). But the matrix band's fluid is not a one-component fluid. Its field is
$\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ with four eigenvalues $\rho_1,\dots,\rho_4$ and a
twelve-parameter frame. Its state is not $(\rho_{\mathrm{num}},\beta)$; it is at least the four densities, the
frame, and the temperature. Its chemical potential is not one number; the central phase gives one, and the
$\mathrm{U}(1)^4$ redundancy that commutes with $P$ gives the others. Its pressure is the trace of a matrix
stress, not a function of one density. The "three fields" count is the scalar's, and the matrix band's thermal
slot cannot be an instance of it.

The same is true, less sharply, at the Proca rung: the vector fluid has a density, a flow, and a spin
polarization. *Spin Fluid Physics* adds one polarization variable, but its spin element is the Dirac rotor's
(`spin-fluid-physics-in-biquaternionic-form.md:22`), and the Proca spin is a different representation. The
"departures" catalogue is therefore a partial multi-component catalogue: spin (spin-half), two-fluid (scalar
condensate), Israel–Stewart (any fluid). The matrix rung's frame is not covered.

**The substitution test.** Take the thermal state of a $\mathrm{SU}(4)$ fluid. The density is a matrix; the
pressure is its trace; the chemical potential is a matrix; the entropy current is still a vector. The article's
$\Gamma_\beta[\varrho]$ with a scalar $\varrho$ cannot be the effective action of that state. The Legendre
transform is over a matrix source, and the stationarity condition is a matrix equation. The article's *form* —
one functional, whose stationarity is the state and whose value is the pressure — survives; its *variables* do
not.

**Action: add a rung dictionary, and decide whether *The Local Thermal State* or the dictionary carries the
general definition.** The dictionary is the single new piece of apparatus this audit recommends. It is a table,
not an article:

| rung | invariant density | flow | pressure | chemical potential | independent thermal data |
|---|---|---|---|---|---|
| Schrödinger | $\lVert\tilde\Xi\rVert^{2}$ | $\vec\nabla_\Phi S/m$ | $p(\rho,\beta)$ | $\mu=-\partial_{t'}S$ | $(\rho,\beta)$; one charge |
| Klein–Gordon | $\lVert\tilde\Xi\rVert^{2}$ | $\partial_{\imath} S/m$ | $p(\rho,\beta)$ | $\mu=-\partial_{t'}S$ | $(\rho,\beta)$; one charge |
| Dirac | $\tilde\Xi^{\dagger}\tilde\Xi$ (a spin density) | the frame direction | the trace of the stress | $\mu$ plus the spin potential | density, spin polarization, $\beta$ |
| Proca | the vector's invariant norm | $A_{\imath}/\varrho$ | the trace of the stress | $\mu$ plus the spin potential | density, polarization, $\beta$ |
| $\mathrm{SU}(4)$ | the four eigenvalues of $P$ | the internal $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath} U_{\mathrm{frm}}$ | $\mathrm{Tr}$ of the matrix stress | a matrix: the central phase plus the $\mathrm{U}(1)^4$ potentials | four densities, the frame, $\beta$ |

The counts in the last column are illustrative and should be fixed by the band; the point is that the scalar
column is the first, not the only one. The dictionary belongs in *The Lagrangian*, after *The Invariant Density*,
because it is the same kind of object: a statement of what the general symbols mean at each rung. Every thermal
article can then say *"the scalar column is worked here; the other columns are in the dictionary."*

If the article is to remain the section's opening definition, the rewrite is small: replace *"the density is the
amplitude squared"* with *"the density is the invariant norm of the band's element"*, add the dictionary
pointer, and keep the one-component sections as the worked column. If the dictionary carries the general
definition, the article can stay as the one-component column with a pointer. The article's honesty at line 224 is
the model; the section's comment is what needs the correction.

**The alternative — move the thermal section to the Klein–Gordon band — is not recommended.** The section's
general results — the free-energy functional, the three tests, the entropy current, the CTP action,
Israel–Stewart — are genuinely carrier-free. Moving them would lose the closure. The right fix is to make the
one-component articles declare their column and add the dictionary.

### 4.3 The kinetic bridge is scalar

The kinetic bridge is load-bearing: the fluid's quantum pressure is read from the Wigner object's
$\frac{1}{2\pi}$-expansion. If the object is scalar, the quantum pressure is scalar.

**The evidence.** *The Wigner Function* defines the standard function for the central case:

> *"For a complex-valued field $\Xi$ on $\mathbb{R}^{3}$ — the central case of the corpus's field, in which the
> vector part is zero."* — `the-wigner-function-in-biquaternionic-form.md:24`

The article is honest about the case: the scalar is named as *"the central case"*, and the element definition
that follows is general — $\tilde W_\Xi$ is an element of $\mathbb{B}$. But the standard function, the marginals
and the closure are the scalar's: the zeroth moment is $\lVert\tilde\Xi\rVert^{2}$ and the first is the current
times the mass. For a spinor, the Wigner object is a matrix in spin space, and its zeroth moment is the spin
density matrix, not a scalar density. For the matrix rung, it is a matrix in the algebra, and the marginal is a
matrix. The article does not define those objects.

*Relativistic Wigner Function and Quantum Kinetics* has a second problem: its title says relativistic, and its
body uses the non-relativistic reduction. The body is honest about it; the title is not:

> *"Write the Hamiltonian of the scalar field's non-relativistic reduction as the element built from the
> operator $H=\lvert\vec u_p\rvert^{2}/2m+V(\vec u_r)$."* —
> `relativistic-wigner-function-and-quantum-kinetics.md:17`

The $\frac{1}{2\pi}$-expansion of the non-relativistic scalar Wigner function is a legitimate article; it is not a
relativistic Wigner article, and it is not a general kinetic bridge.

**The substitution test.** Take a Dirac field. The Wigner transform is a $4\times4$ matrix (or a $2\times2$
matrix in the chiral basis); its marginals are the density matrix and the current, and the spin part is a
separate moment. The scalar definition's *"zeroth moment is the density"* does not transfer. Take the $\mathrm{SU}(4)$
matrix field. The Wigner object is a matrix; the marginal is a matrix; the quantum pressure is a trace. The
scalar bridge cannot produce the matrix fluid's quantum pressure.

**Action.** Two options, in order of preference:

1. **Rewrite *The Wigner Function* for a general element.** Define $\tilde W_\Xi$ as the Wigner transform of the
   band's element, with the internal index left open; take the trace over the internal index for the scalar
   marginal; state that the spin and matrix cases keep the index. Add the spin case as a worked example. This is
   a medium rewrite, but it preserves the bridge's slot.
2. **Retitle and move *Relativistic Wigner*.** The current article is *The $\frac{1}{2\pi}$ Expansion of the Scalar Wigner
   Function*; it belongs in the non-relativistic category, beside the Wigner article's non-relativistic
   reduction. If a relativistic Wigner article is wanted, it is a separate article and must use the relativistic
   Hamiltonian, not $p^{2}/2m+V$.

The second is the cheaper action and the more honest one. The first is the one that keeps the category's promise.

### 4.4 The two-dimensional special topic: *Bosonization*

**The evidence.** The article is explicit:

> *"Bosonization is the statement that a theory of fermions in two spacetime dimensions is the same theory as a
> theory of bosons."* — `bosonization-in-two-dimensions-in-biquaternionic-form.md:5`

> *"The two-dimensional arena is a restriction, and the framework must be reduced to it."* — `:15`

It is also outside the hub's list: the menu's comment says *"the hub's eight, one of which the section above
carries, and bosonization beside them"* (`physics.md:921`). The eight are the objects every later computation
uses; bosonization is beside them, not among them. The category's own menu already treats it as an appendage.

**Why it matters.** The section *The Objects Built on the Ladder* is the list of general objects. Bosonization is
a two-dimensional equivalence between a fermion and a boson; it does not apply to a four-dimensional Proca field,
and it does not apply to the $\mathrm{SU}(4)$ matrix field. It is a special topic, not a general tool. A reader
who takes the section's title seriously will expect a tool that works at every rung.

**Action: move.** The natural home is *Other aspects*, beside *The Spectral Triple of the Biquaternion Algebra*,
which is also an external programme. If the corpus wants a special-topics list, this is its first entry. If it
stays in the quantum section, retitle it *Bosonization in Two Dimensions in Biquaternionic Form* and put it after
the general objects, with a one-sentence scope. The move is preferred: the section's title is *Objects Built on
the Ladder*, and bosonization is not built on the ladder; it is a duality between two theories.

### 4.5 The one-rung instance in the general force section: *A Matrix-Valued Charge*

**The evidence.** The article says exactly what it is:

> *"The corpus's matrix rung does neither, and this article's claim is that it cannot: at that rung there is no
> charge to contract, and what appears in place of a contraction is a commutator."* —
> `a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead.md:5`

> *"It is one of the two articles in From the Fluid to the Force that state the general form of a force block, and
> it is the one that carries the matrix-valued case."* — `:13`

The other article in the section, *Differentiating a First-Order Transport Law*, is general. This one is the
$\mathrm{SU}(4)$ instance. The section is therefore a general article plus an instance, presented under a general
title.

**Why it matters.** The user's test is precisely this: *"the tools should apply as well in the case of Proca than
in the case of SU4."* This tool applies only in the case of $\mathrm{SU}(4)$. It is a correct and valuable
article; it is not a general tool. The section's title *From the Fluid to the Force* suggests a general force
block, and the menu's comment says *"what a force block owes in inventory"* — which is general — but the
matrix-charge article is the instance that fills one column.

**Action: move, or rename the section.** The cleaner move is to *Biquaternion Universe Primordial Model*, beside
*The Primordial Force Law and the Two Wong Terms*, where the $\mathrm{SU}(4)$ force law already lives. The article
cites that law (`:15`), and the primordial category is where the matrix rung's force apparatus belongs. If it
stays, rename the section *The General Force Block and Its Matrix Instance* and add a one-line banner to the
article: *"the $\mathrm{SU}(4)$ column; the general block is the companion article."* The move is preferred
because the category's general section should not depend on one rung's representation.

### 4.6 The historical ledger: *The Thermodynamics of a Quantum Fluid: Status*

**The evidence.** The article is a status record for a category that no longer exists:

> *"The category this article audits is dissolved. Seventeen of its articles are now the section ... in
> Biquaternion Universe Action."* — `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.md:3`

> *"four of its twenty-two articles transcribe ... and the remaining eighteen..."* — `:16`

The current section has twenty articles, not twenty-two; the "four transcriptions" and "eighteen" are the old
category's counts; the article itself says *"the counts are the record's, not the section's"* (`:10`). It is a
ledger, not a step of the chain.

**Why it matters.** The category's chain is a sequence of tools; a ledger of a dissolved category is not a tool.
It is useful as history, and it is honest about being history, but it sits in the published section as if it
were the closure's final step. A reader who reaches it expecting the status of the *current* section gets the
status of a different, larger category.

**Action: move internal, or update.** The clean move is to `articles_internal/` (not published), where the other
status notes live. If it stays published, retitle it *The Thermodynamics Section: Status of the Derivation*,
update the counts to the current twenty, and change *"the category this article audits is dissolved"* to *"the
category this article audited is now this section."* The first is preferred: the section does not need a
historical ledger in its chain.

### 4.7 Cross-reference drift (not a generality failure, but found)

Three stale references were found while checking scope. They are not verdicts; they are edits.

| where | says | should say |
|---|---|---|
| `the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.md:13` | the renormalization group is in *From the Action to the Field Equation* | it is in *The Euclidean Reading, the Anomaly and the Index*; the menu moved it (`physics.md`, main comment) |
| `the-quantisation-hub...:5` | *"The sixteen articles"* | the section has 25 articles; the sixteen are the import list, not the section count. Add one sentence. |
| `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.md:3,16` | 22 articles, 4 transcriptions, 18 framework | 20 articles in the current section; the old counts are the record's |

The hub's title is not wrong — the sixteen are a real list — but the reader needs the distinction. The ledger's
counts are the record's, and the article says so; the problem is that the record is presented as the section's
status.

### 4.8 What is correctly narrower, and should not be "fixed"

The audit's most important negative finding: **the articles that are narrower than the five rungs are not
defects.** They are the category's way of handling classes that are genuinely narrower, and they say so.

| class | articles | condition | why it is correct |
|---|---|---|---|
| local symmetry | 9–13 | a global symmetry made local | a scalar without a global phase has no minimal coupling; the article says so |
| gauge redundancy | 63–65 | a connection with a redundancy | Proca has no ghost sector; the massive case is the control |
| spin-carrying fluid | 35–36 | a fluid whose elements carry spin | the spin element is the rotor's; the article says so |
| one-mode truncation | 44, 55 | the finite algebra hosts one fermionic mode | the field-level object is outside $\mathbb{B}$; the articles say so |
| one-mode realization | 50, 57 | the algebra's exact computation is the one-mode case | the theorem is general; the realization is labelled, and a scope sentence is the only action |

The failure mode is not "this article is narrower than the category" — the three scalar-bound articles say so
too. It is "this article is narrower than the category, the category gives it a general slot, and a later general
article uses it as general." The five classes above are correctly placed; the scalar-bound articles are
correctly labelled but wrongly slotted.

## 5. The Action List, in Priority Order

### 5.1 Actions by priority

**The eight actions beyond a scope sentence.** These are the three **S** (rewrite), the three **I** (move) and
the two **R** (move or update) rows.

| priority | article | action | why | effort |
|---|---|---|---|---|
| **P1** | *Hamiltonian Field Theory* | rewrite in place: generic Legendre transform + regularity table + bracket on a module; scalar as the first column | load-bearing for three later sections; currently scalar-only | high |
| **P2** | *The Wigner Function* | rewrite for a general element; add the spin case | the kinetic bridge's marginals are scalar | medium |
| **P2** | *Relativistic Wigner Function* | retitle *The $\frac{1}{2\pi}$ Expansion of the Scalar Wigner Function* and move to the non-relativistic category, or rewrite the relativistic case | the title says relativistic; the body is non-relativistic scalar | low (move) |
| **P2** | *The Two-Fluid Model* | move to the KG band or the non-relativistic/condensed-matter category; if kept, retitle as the scalar condensate | the model is one scalar field's state, not a general fluid | low |
| **P2** | *A Matrix-Valued Charge* | move to *Biquaternion Universe Primordial Model* beside *The Primordial Force Law and the Two Wong Terms* | the article is the $\mathrm{SU}(4)$ column, not a general tool | low |
| **P2** | *Bosonization* | move to *Other aspects* or a special-topics list; if kept, retitle *in Two Dimensions* and put it after the general objects | a 2D duality, not a general object built on the ladder | low |
| **P3** | *The Thermodynamics Ledger* | move internal, or update to the current twenty-article section | a record of a dissolved category, not a step | low |
| **P3** | *The Quantisation Hub* | update the RG cross-reference; add the section-count sentence | stale cross-reference | low |

**The three thermal articles at section priority.** These are **C** or **U1** at the article level, but the
section's promise cannot be kept without them. The action is the rung dictionary plus a scope sentence, not a
rewrite of each article.

| priority | article | action | why | effort |
|---|---|---|---|---|
| **P1** | *The Local Thermal State* | keep the one-component article; add the rung dictionary; define the general density by the invariant norm | the section claims to apply to every band; the matrix band is not one-component | high |
| **P1** | *The Chemical Potential* | add the multi-component scope; the matrix rung has several potentials | inherits the one-component count | medium |
| **P1** | *The Equation of State* | keep; add the multi-component pointer | inherits the one-component pair $(\rho,\beta)$ | low |

### 5.2 Scope sentences and pointers (eight articles)

These need one sentence at the top and, where useful, one pointer. They are not rewrites. The Chemical Potential
row also carries the dictionary action of §5.1; for it the sentence is the minimum, not the whole fix.

| article | sentence to add |
|---|---|
| *Noether's Theorem* | *"The scalar, Dirac and Maxwell cases are worked; the Proca and matrix currents are the same construction with the trace pairing, and are stated in their bands."* |
| *Stress–Energy* | *"The scalar and electromagnetic tensors are worked; the spinor, Proca and matrix tensors are in their bands."* + a pointer table |
| *The Free-Energy Functional* | *"The order parameter is a scalar amplitude; for a matrix rung it is a matrix and the trace replaces the scalar."* |
| *The Chemical Potential* | *"The one-component identification is worked; a fluid with several conserved charges has one potential per charge."* |
| *The Wick Theorem* | *"The exact identity is the one-mode identity; the field-level theorem is standard and transcribed."* |
| *The Functional Integral* | *"The factorization is proved for a central kinetic operator; for a non-central operator the integral is on the module and the determinant is the module determinant."* |
| *The LSZ Reduction* | *"The scalar and spin cases are worked; the matrix amputation is the matrix action."* |
| *The Spin–Statistics Theorem* | *"The theorem is general; the algebra's realization is the one-mode fermionic case."* |

### 5.3 What needs no action (fifty-two articles)

The 33 **U**, the 15 **C** and the 4 **X**. The list is the table's rows; the point is that the
field-equation-to-fluid chain — the field equation, the fluid criterion, the five steps, the force block — is
genuinely general, and the Lagrangian's invariant-density and stationary-action articles are general too. The
defects are concentrated in one slot of the Lagrangian (the Hamiltonian), in the two continuations (thermal and
kinetic), and in the appendages (the 2D duality, the matrix instance, the ledger). That is a much better result
than a category-wide failure, and it should be stated as such.

## 6. The Systemic Recommendation: A Rung Dictionary

**The proposal.** Add one table, not one article, to *The Lagrangian*, after *The Invariant Density*. Call it
*The Rung Dictionary*. It has five columns (the rungs) and rows for the objects every general article uses:

| row | Schrödinger | Klein–Gordon | Dirac | Proca | $\mathrm{SU}(4)$ |
|---|---|---|---|---|---|
| the field | $\tilde\Xi=\varrho e^{i\theta}\varepsilon_{\mathrm{wrd}} e_t$ | $\varrho e^{i\theta}\varepsilon_{\mathrm{wrd}} e_t$ | $\varrho e^{i\theta}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | $\varepsilon_{\mathrm{wrd}} i\varrho\tilde U_{\Psi,\mathrm b}$ | $U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ |
| the invariant density | $\lVert\tilde\Xi\rVert^{2}$ | $\lVert\tilde\Xi\rVert^{2}$ | $\tilde\Xi^{\dagger}\tilde\Xi$ | the vector norm | the four eigenvalues of $P$ |
| the flow | $\vec\nabla_\Phi S/m$ | $\partial_{\imath} S/m$ | the frame direction | $A_{\imath}/\varrho$ | the internal $\Omega_{\imath}$ |
| the conjugate momentum | $\pi=\partial\mathcal{L}/\partial\dot{\tilde\Xi}$ | the scalar $\pi$ | the first-order bilinear | the constrained vector momentum | the matrix momentum |
| the Legendre transform | regular | regular | singular (second class) | singular (second class) | singular on the constrained surface |
| the pressure | $p(\rho,\beta)$ | $p(\rho,\beta)$ | the trace of the stress | the trace of the stress | the trace of the matrix stress |
| the chemical potential | $\mu=-\partial_{t'}S$ | $\mu=-\partial_{t'}S$ | $\mu$ + spin potential | $\mu$ + spin potential | a matrix: central phase + $\mathrm{U}(1)^4$ |
| the thermal data | $(\rho,\beta)$ | $(\rho,\beta)$ | density, spin, $\beta$ | density, polarization, $\beta$ | four densities, frame, $\beta$ |
| the kinetic order | 1 | 2 | 1 | 2 | 2 |
| the pairing | Hermitian | Hermitian | the spinor pairing | the vector pairing | the trace |

**Why a dictionary and not a new article.** The category already has the five-by-five matrix in *Five Steps*
for the fluid side. The thermal and quantum sides need the same object, and a table is enough. An article would
repeat the matrix and add prose; the corpus's own style is to state the matrix once and cite it. The dictionary
is the natural companion to *The Invariant Density* and *Five Steps*.

**What it fixes.** Every **U1** article can then say *"the scalar column is worked here; the other columns are
in the dictionary."* The **S** articles (Hamiltonian, Wigner) can use the dictionary's rows for the Legendre
transform and the Wigner marginal. The **C** and **I** articles (spin fluid, Frenkel, two-fluid) can point to the
column they inhabit. The dictionary does not make the one-component articles general; it makes their scope
visible and gives the band slots a common target.

**What it does not fix.** The matrix rung's thermal state is still a research problem: the four densities, the
frame, the matrix chemical potential and the matrix pressure need a dynamics, and the dictionary can only name
the slots. The audit does not claim the matrix thermodynamics is solved; it claims the category should not say
it is solved by the one-component articles.

## 7. What This Audit Does Not Claim

- **It does not claim every article must compute every rung.** A general article may work one column. The claim
  is that the *statement* must be readable at every rung, and the column must be labelled.
- **It does not claim the conditional articles are failures.** The gauge, spin, one-mode-truncation and
  finite-level articles are the category's correct way of handling narrower classes. They are marked **C**, not
  **S**; the one-mode *realizations* are **U1**, with a scope sentence as their only action.
- **It does not check the physics.** The numerical and algebraic correctness of the articles is the referee
  audits' business. This audit reads scope.
- **It did not edit.** Every action in §§3–5 is a recommendation, and the file was review only when written.
  The editorial pass that followed is recorded in §9 and is separable: a reader who disagrees with an execution
  can read the verdict and the recommendation without it.
- **It does not treat the menu's comments as infallible.** Where the menu's comment and the article disagree
  (the thermal section's "every band" and the article's "one-component"), the audit reports both and recommends
  the article's honesty be promoted to the section.

## 8. Verification

*First pass. The counts here are the record of that pass; §10.5 is the current verification.*

**The count.** 68 articles in seven sections: 5 + 9 + 4 + 20 + 2 + 25 + 3. The article list was extracted from
`physics.md` by the menu's `<a href>` entries and checked against the `articles_physics/` files; the section
counts are the menu's.

**The evidence.** Every verdict that rests on a specific scope sentence quotes it with a line number; the
**C** and **X** verdicts are read from the section's declared condition and title. The quotations were read from
the files, not from a secondary summary. The key lines are:

- `hamiltonian-field-theory-in-biquaternionic-form.md:5` — the central scalar.
- `the-local-thermal-state-of-a-fluid.md:25,224` — the scalar polar density; the one-component limitation.
- `the-chemical-potential-is-the-phases-frequency.md:5` — the three-field count.
- `the-equation-of-state-in-biquaternion-form.md:31` — the one-component pair.
- `the-wigner-function-in-biquaternionic-form.md:24` — the central case.
- `relativistic-wigner-function-and-quantum-kinetics.md:17` — the non-relativistic scalar reduction.
- `bosonization-in-two-dimensions-in-biquaternionic-form.md:5,15` — two dimensions; the restriction.
- `a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead.md:5,13` — the matrix
  rung.
- `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.md:3,16` — the dissolved category; the counts.
- `the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.md:13` — the stale RG location.
- `the-lagrangian-and-the-second-quantisation.md:5` — the KG/Dirac/Proca scope.

**The menu's promises.** `physics.md:545` (no carrier of its own), `:554` (no particular group), `:695` (stated
once, applied per band), `:707` (the band's slot carries the instance).

**The method.** For each article: read the introduction and the scope paragraph; search the displayed results for
the carrier symbols (`\xi`, `\varrho`, `\tilde\Xi`, `\tilde U`, `P`, `U_{\mathrm{frm}}`, `\mathrm{SU}(4)`,
`\mathrm{Proca}`, `\mathrm{Dirac}`); apply the substitution test; assign the code. The codes are in §2. The
table is in §3. The actions are in §4–§5.

**The result, in one line.** The field-equation-to-fluid chain is general; the Hamiltonian slot is scalar; the
thermal continuation is one-component; the kinetic bridge is scalar; the quantum continuation is one-mode but
carrier-general. Eight articles need an action beyond a scope sentence, eight need a scope sentence, and
fifty-two need nothing. The single most valuable new object is the rung dictionary, because it turns the
category's scalar default into a visible column and makes the five-rung claim checkable article by article.

## 9. Applied: What Was Executed, and What the Category Counts Now

**The pass, in one line.** Every **S** and **I** verdict was acted on (six of six), every **U1** article received
its scope sentence (eight of eight), both **R** records were repaired, and the dictionary was written. **One
recommendation was deliberately not executed**: the optional move of *The Discrete Lattice and the Thermal Circle*
(25), which the audit itself marked optional and which is a comparison of two disciplines rather than a misfiled
step.

**The count after the pass.** 69 articles in seven sections — 6 + 9 + 4 + 20 + 2 + 24 + 4. The dictionary adds one
to *The Lagrangian*; bosonization moves one out of the quantum section into *Other aspects*, so that section reads
24 and not 25. **The two numbers the audit's §8 gave are therefore superseded, and the reason for each is a
single article.**

### 9.1 Executed as recommended

| # | verdict | article | what was done |
|---|---|---|---|
| 3 | **S** | *Hamiltonian Field Theory* | new `## The Generic Case: The Legendre Transform on a Module` (module and dual module, $\Pi=\delta L/\delta(\partial_{t}X)$, the Hessian, the regularity table at the five rungs, the bracket as the inverse Hessian, the Dirac bracket where it fails); `## The Other Four Columns` promoted from `###` and reordered; `## What the Transcription Does and Does Not Give` and `## Summary` reframed per column, with the generic statement first and the Klein–Gordon column labelled as the worked one; three notation rows added. |
| 26 | **S** | *The Wigner Function* | the zeroth marginal restated as the element $\tilde\Xi^{*}\tilde\Xi$ with $\mathrm{Sc}$ taken, in the introduction, in the definition and in the derivation; new `## The Internal Index` with the four columns — nothing at the central rungs, the spin density at the Dirac rung, the polarization one rank higher at the Proca rung, the four partial densities at the matrix rung — and the pressure as the scalar part of the second moment. |
| 27 | **S** | *Relativistic Wigner Function* | retitled ***The $\frac{1}{2\pi}$ Expansion of the Wigner Function: The Kinetic Equation and Its Relativistic Bookkeeping***, with a scope paragraph separating the two halves: the expansion is the non-relativistic reduction's and fills the scalar column, the bookkeeping of the drift, the flow and the shell is relativistic, and the four-dimensional transform with the shell built in is named as not written. |
| 37 | **I** | *The Two-Fluid Model* | kept, with the scope banner the audit's rule 4 asks for: one amplitude, two densities, no internal index, and the spin axis named as the spin-fluid articles'. |
| 40 | **I** | *A Matrix-Valued Charge Cannot Be Contracted* | kept, with a new `## The Column This Article Works, and the Columns It Does Not`, which states the trichotomy as general and names the other three columns' fillers. |
| 58 | **I** | *Bosonization* | retitled ***Bosonization in Two Dimensions***, a two-dimensionality banner in the first paragraph, and moved from *The Objects Built on the Ladder* to *Other aspects*, with the objects' list corrected to eight. |
| 38 | **R** | *The Thermodynamics of a Quantum Fluid: Status* | the status paragraph now states the section's own count (twenty), says the twenty-two are the record's rows, and defines *the category* and *the section* as two different objects. |
| 42 | **R** | *The Quantisation Hub* | the renormalization group's location corrected to *The Euclidean Reading, the Anomaly and the Index* (in both the article and the menu's comment, which was wrong in the same way), and the section's count stated (twenty-four) with the sixteen declared to be an import list and not a census. |
| 6 | **U1** | *Noether's Theorem* | a scope paragraph: the theorem universal, the pairing column-dependent, the scalar and Dirac columns worked, the rest named. |
| 7 | **U1** | *Stress–Energy* | a scope paragraph: the two columns worked are the two ends of the ladder, and the column-dependent object is the improvement term. |
| 20 | **U1** | *The Free-Energy Functional* | a scope paragraph: the functional general, the trace the rung's, the matrix rung's effective potential named as unwritten. |
| 29 | **U1** | *The Chemical Potential* | a scope paragraph: the identification general over words with a phase, the count three the one-component column's, the four matrix potentials named. |
| 50 | **U1** | *The Wick Theorem* | a scope paragraph: the contraction is the rung's two-point function and becomes an internal-space matrix at the rungs with an index. |
| 51 | **U1** | *The Functional Integral* | a scope paragraph: the measure over the rung's module, the determinant the module's, the matrix rung's representative-and-ghost structure cited. |
| 56 | **U1** | *The LSZ Reduction Formula* | a scope paragraph: the four operations general, the scalar reduction worked and the spin stated, the vector and matrix reductions not written — with the Gauss law as the structural reason at the matrix rung. |
| 57 | **U1** | *The Spin–Statistics Theorem* | a scope paragraph: the two classes the algebra hosts decided, the matrix rung's Dirac-bracket promotion declared out of scope. |
| 30 | **C** | *The Equation of State* | the multi-component pointer added: the pair is the scalar column's, the further arguments are the dictionary's rows, and homogeneity, positivity and Gibbs–Duhem do not change when they are added. |
| 35 | **C** | *Spin Fluid Physics* | the sentence the audit asked for: the Dirac spin is the rotor's, the Proca spin is the antisymmetric part of the bilinear, one index against two, and the two are not identified. |
| 36 | **C** | *Spin Conservation and the Frenkel Condition* | the banner: every display is the Dirac rotor's; no value, no gyromagnetic ratio, no other rung's spin; the Proca and matrix cases named. |
| 41 | **C** | *The Lagrangian and the Second Quantisation* | the bridge's scope declared: the route's rows are the relativistic one-particle actions, the Schrödinger row is canonical and needs no separate Peierls step, the matrix row is absent because its promotion is not written. |
| 55 | **C** | *The S-Matrix* | the first-paragraph scope sentence: the object is the one-mode truncation and the spin-$\tfrac12$ column's, with the field's S-matrix declared outside the algebra. |
| 25 | **X** | *The Discrete Lattice* | not moved. The audit marked the move optional; the article is a comparison of two discreteness disciplines, and it is a reasonable occupant where it is. |

### 9.2 Executed differently from the recommendation, and why

**1. The dictionary is a page and not a table inside *The Lagrangian*.** §6 asked for one table inserted after
*The Invariant Density*. The table grew to thirteen rows (the audit proposed ten) because the constraint count, the
bracket and the force slot are rows a general article substitutes, and a thirteen-by-five table with the scope
rules that make it usable does not sit inside another article without swallowing it. **The intent of §6 is kept and
the form is changed**: it is one table, in one place, cited by the articles it serves, and it is the sixth entry of
*The Lagrangian* where §6 wanted it. Its three limits — the matrix thermodynamics, the two spin representations, the
group-content question — are its closing section, so that the table cannot be read as a claim that the matrix rung
is solved.

**2. Article 40 was kept rather than moved.** §4.5 offered a move to *Biquaternion Universe Primordial Model*,
beside *The Primordial Force Law*. The article's first half is a classification of couplings that holds at every
rung, and moving it into the $\mathrm{SU}(4)$ block would have made the general statement look like the block's
instance — the defect the audit names, in the other direction. **The scope section does what the move would have
done and keeps the general statement general**: the trichotomy is declared universal, the matrix column is named as
the one worked, and the other three columns' fillers are stated.

**3. Article 37 was kept rather than moved.** §4.4 preferred a move to the Klein–Gordon band. The article is cited
by the thermal section's ledger and by *The Local Thermal State*, and moving it would have left the two-fluid
description of a one-component fluid in a section whose other articles are general. **The banner is the audit's own
rule-4 alternative** — *"if kept, retitle as the scalar condensate"* — and the title was left as it stood because
it names the model and the new first paragraph names its carrier, which is the pairing the audit asks for.

**4. Article 27 was retitled rather than moved.** §4.3 offered *"retitle and move, or rewrite the relativistic
case"*. The article does have a relativistic section — the flow element, the shell constraint, the off-shell
broadening — so the honest repair was to separate the two halves in the title and in a scope paragraph, and to move
nothing. **The alternative, a move to the scalar band, would have hidden the relativistic section.**

### 9.3 Verification of the pass

**Links.** Every relative link in the 23 modified articles resolves to a file under `articles_physics/`
(0 broken); `physics.md` has 748 `href` targets and 0 missing files, and no article is listed
twice.

**Delimiters.** The inline and display math in all 23 modified files is balanced (the `$$` count is even in each,
and the residual `$` count after removing the display pairs is even in each).

**Counts.** The seven sections of *Biquaternion Universe Action* read 6 + 9 + 4 + 20 + 2 + 24 + 4 = 69 from the
menu's entries, and the 69 files exist.

**Cross-references.** The three references into the dictionary — *the pairing row* (Noether, Stress–Energy), *the
thermal-data row* (the two-fluid article, the local thermal state, the equation of state), *the chemical-potential
row* (the chemical potential article), *the pressure row* (the Wigner article) — name rows the table has. The
references into *The Other Four Columns* (from the dictionary's Further Reading) name a section the Hamiltonian
article has.

### 9.4 What the pass did not do

- **The matrix rung's thermodynamics is still open.** The dictionary names four densities, a frame and four
  potentials; nothing computes them. The audit's §6 said the table would make the gap visible and not close it, and
  that is what happened.
- **The matrix rung's Hamiltonian is still unwritten.** Article 3's `## The Other Four Columns` names the gap
  rather than filling it, because filling it needs the ghost sector and the constraint algebra that the machinery
  article builds for the determinant and not for the bracket.
- **The Proca and matrix Wigner elements are still unwritten.** Article 26 states their rank and location and says
  in the same breath that the construction is not in the corpus.
- **Article 25's optional move was declined**, as recorded above.
- **The menu's comments are updated where a claim changed** (the Hamiltonian, the two Wigner articles, the two
  thermal articles, the matrix charge, the objects' list, *Other aspects*, the hub), and left alone where they were
  already accurate. A reader who compares an old comment to a new article will find the comment changed only where
  the article's scope changed.

**The result, in one line.** The category's general statements are now labelled where they are general and
column-labelled where they are not; the scalar default is a visible column with a table behind it; the three
instances live where their rung lives or carry a banner saying why they do not; and the two records that had drifted
count what they now count.

## 10. The Second Pass: The Category as It Now Stands

**Why a second pass.** §3 answered the question for the category as it was before the editorial pass. The pass
changed one rewrite per **S** row, moved one article, repaired two records and added an article, so the question has
to be put again: *is every article of the category general, and is every non-general article labelled?* §10 answers
that for the 69 articles of the menu as it now reads. **It re-derives the verdicts; it does not carry them over.**

### 10.1 The method, and what it changed

**The method is the first pass's, applied to the current files.** For each of the 69: read the introduction and the
scope paragraph, take the carrier symbols out of the displayed results, apply the substitution test — replace the
carrier by a Proca field and by an $\mathrm{SU}(4)$ matrix field and see whether the display still parses — and
assign a code. Three instruments were added to the first pass's:

1. **The dictionary as a test.** The 69's rows are now checkable against one table. Where an article's display and
   the dictionary's row disagree, one of the two is wrong: §10.3 **F1** is exactly that, and the dictionary found an
   article the first pass had cleared.
2. **An overclaim search.** Every occurrence of *every rung*, *at all rungs*, *every field* and *any field* was read
   against the article's own scope. Fourteen articles use the phrases; thirteen use them correctly, and §10.3 **F3**
   is the one that does not.
3. **A link audit.** A scope sentence is only a mechanism if a reader can follow it. §10.3 **F5** counts where the
   dictionary is named and where it is linked, which are not the same set.

**What the pass changed against §3.**

| no. | first pass | now | why |
|---|---|---|---|
| 3 | **S** | **U1** | the generic case is written: module, dual module, the Hessian, the regularity table at five rungs; the Klein–Gordon column is labelled as the worked one |
| 26 | **S** | **U1** | the zeroth marginal is the element, the scalar extraction is stated, and the internal index is tabled at four rungs |
| 27 | **S** | **U1** | retitled and scoped: the expansion is the scalar column's, the bookkeeping relativistic |
| 6, 7, 20, 29, 50, 51, 56, 57 | **U1** | **U1** | the scope sentence exists in each; the verdict is unchanged and the *action* is closed |
| 37, 40 | **I** | **I** | kept in place with a banner and a scope section respectively (§9.2) |
| 58 | **I** | **I** | retitled *in Two Dimensions*, moved to *Other aspects* |
| 38, 42 | **R** | **R** | the records now count what they now count |
| 19 | **U** | **C** | **new finding F1**: the trace is the algebra's, not the module's |
| 21 | **U** | **C** | **new finding F2**: the state space is the algebra's own qubit |
| 25 | **X** | **X** | the optional move was declined, deliberately (§9.2) |
| 69 | — | **A** | the rung dictionary, new apparatus |

**The headline of this table is the column that is empty.** No article of the category is **S** any more. The three
that were are now scoped examples, and the two that remain unlabelled are conditional by nature, not scalar-bound.

### 10.2 The verdict table, second pass

Numbers are the stable identifiers of §3; 69 is the dictionary. Every row was re-read, not carried over.

**The Lagrangian (6)**

| no. | article | verdict | note |
|---|---|---|---|
| 1 | *The Invariant Density* | **U** | the three requirements are pairing-level; the matrix rung's trace is stated |
| 69 | *The Rung Dictionary* | **A** | thirteen rows by five columns; the reference the other articles cite; asserts nothing of its own |
| 2 | *The Relativistic Particle* | **U** | one general element, four coupled equations; the non-relativistic case is elsewhere |
| 3 | *Hamiltonian Field Theory* | **U1** | generic case, then the regularity table, then the Klein–Gordon column; the $\mathrm{SU}(4)$ Hamiltonian is named as unwritten |
| 4 | *The Inverse Problem* | **U** | a property of the equation, not of the carrier |
| 5 | *The Dirac–Bergmann Algorithm* | **U** | the count is tabulated at five rungs |

**From the Action to the Field Equation (9)**

| no. | article | verdict | note |
|---|---|---|---|
| 6 | *Noether's Theorem* | **U1** | scope paragraph; scalar and Dirac columns worked, Proca and matrix named |
| 7 | *Stress–Energy* | **U1** | scope paragraph; the improvement term is the column-dependent object |
| 8 | *Belinfante–Rosenfeld* | **U** | the antisymmetric part is the divergence of the spin density; the spin-carrying class is named |
| 9 | *The Minimal Coupling* | **C** | condition: a global phase symmetry |
| 10 | *The Covariant Derivative* | **C** | condition: a local symmetry |
| 11 | *Curvature and Bianchi* | **C** | condition: a connection |
| 12 | *Non-Abelian Connections* | **C** | condition: a non-abelian local symmetry |
| 13 | *The Yang–Mills Equation* | **C** | condition: a connection; the trace is chosen for cyclicity |
| 14 | *Particle Spins* | **U** | the three carriers are algebra-level, not rungs |

**From the Field Equation to the Fluid (4)**

| no. | article | verdict | note |
|---|---|---|---|
| 15 | *Criterion for a Fluid Equation* | **U** | one polar coordinate's equation; the count and the rank condition at five rungs |
| 16 | *Five Steps* | **U** | the five-by-five matrix, every column filled |
| 17 | *The Spare Derivative* | **U** | the manufacturing is per rung: differentiation, projection, algebraic derivative |
| 18 | *Base-Valued versus Internal* | **U** | the discriminator is where the velocity lives; all five rungs sorted |

**From the Fluid Equations to Thermodynamics Equations (20)**

| no. | article | verdict | note |
|---|---|---|---|
| 19 | *The Partition Function* | **C** | condition **now stated**: $Z=\mathrm{Tr}_{\mathcal M}\exp(-\beta H)$ with $2\,\mathrm{Sc}$ the $\mathbb{C}^{2}$ case — **F1, patched** |
| 20 | *The Free-Energy Functional* | **U1** | scope paragraph; the functional general, the trace the rung's |
| 21 | *Quantum Thermodynamics* | **C** | condition **now stated**: the state space is $\mathbb{B}_{\Psi}$, one qubit; the $\log2$ ceiling is the $d=2$ case — **F2, patched** |
| 22 | *The Matsubara Formalism* | **U** | $Z=\mathrm{Tr}\exp(-\beta H)$ as written; nothing depends on the field's spin |
| 23 | *Equilibrium Partition Function in a Moving Frame* | **U** | a boost is a change of frame |
| 24 | *Schwinger–Keldysh* | **U** | the contour and the doubled field are carrier-free |
| 25 | *The Discrete Lattice and the Thermal Circle* | **X** | two disciplines of discreteness compared; not a step |
| 26 | *The Wigner Function* | **U1** | internal-index table at four rungs; the scalar column worked |
| 27 | *The $\frac{1}{2\pi}$ Expansion of the Wigner Function* | **U1** | scope paragraph separating the two halves of the title |
| 28 | *The Local Thermal State* | **C** | condition: one-component; the shape every column must have is stated |
| 29 | *The Chemical Potential* | **U1** | scope paragraph; the four matrix potentials named |
| 30 | *The Equation of State* | **C** | condition: one-component; the multi-component pointer added |
| 31 | *The Local Entropy Current* | **U** | base-valued and Hermitian; entropy is additive over the fibre, which is why it is column-blind — **F4** |
| 32 | *Covariant Local Equilibrium* | **U** | a transcription of the rigidity condition |
| 33 | *The Closed-Time-Path Action* | **U** | the doubled field and the influence functional are carrier-free |
| 34 | *Causal Dissipative Fluid Physics* | **U** | Israel–Stewart is a general fluid theory, and the article says so |
| 35 | *Spin Fluid Physics* | **C** | condition: elements carry spin; the Proca spin named as a different representation |
| 36 | *Spin Conservation and the Frenkel Condition* | **C** | banner, and the quantifier narrowed to fields whose word carries a rotor — **F3, patched** |
| 37 | *The Two-Fluid Model* | **I** | the scalar condensate, with the banner §9.2 records |
| 38 | *The Thermodynamics of a Quantum Fluid: Status* | **R** | the record's rows and the section's count are now distinguished |

**From the Fluid to the Force (2)**

| no. | article | verdict | note |
|---|---|---|---|
| 39 | *Differentiating a First-Order Transport Law* | **U** | the three kinds of term are a property of a divergence |
| 40 | *A Matrix-Valued Charge Cannot Be Contracted* | **I** | the matrix rung's instance; the scope section keeps the trichotomy general |

**From the Field Equation to the Quantum Field (24)**

| no. | article | verdict | note |
|---|---|---|---|
| 41 | *The Lagrangian and the Second Quantisation* | **C** | condition: the relativistic one-particle actions; the matrix row's absence declared |
| 42 | *The Quantisation Hub* | **R** | sixteen is an import list, not a census; the RG's location repaired |
| 43 | *The Biquaternion Vacuum* | **U** | the minimal idempotent is algebra-level |
| 44 | *Fock Space and Creation/Annihilation* | **C** | the algebra hosts one fermionic mode; a capacity count, not a carrier choice |
| 45 | *The Grading and Fermion Parity* | **U** | an inner automorphism of the algebra |
| 46 | *The Superalgebra Reading* | **U** | the graded commutator and the odd extension |
| 47 | *The Hermitian GNS Construction* | **U** | state, GNS data, Hermitian pairing |
| 48 | *Bogoliubov Transformations* | **U** | one mode inside the algebra, the many-mode coset stated |
| 49 | *Reeh–Schlieder* | **U** | the theorem is standard; the finite algebra realises what it can and the article says which half |
| 50 | *The Wick Theorem* | **U1** | scope paragraph: the contraction is the rung's two-point function |
| 51 | *The Functional Integral* | **U1** | scope paragraph: the measure and the determinant are the module's |
| 52 | *The Functional Determinant* | **U** | the determinant of a module operator |
| 53 | *The Generating Functional and the Effective Action* | **U** | the Legendre transform and the loop expansion are carrier-free |
| 54 | *Schwinger–Dyson and Ward–Takahashi* | **U** | the total-derivative argument, stated for scalar, spinor and connection |
| 55 | *The S-Matrix* | **C** | condition: the one-mode identification; the scope sentence is now in the first paragraph |
| 56 | *The LSZ Reduction Formula* | **U1** | scope paragraph: four operations general, two reductions worked |
| 57 | *The Spin–Statistics Theorem* | **U1** | scope paragraph: the matrix rung declared out of scope |
| 58 | *Bosonization in Two Dimensions* | **I** | the two-dimensional restriction, stated and titled; in *Other aspects* |
| 59 | *The Renormalization Group* | **U** | a property of the measure |
| 60 | *Interpretation of the Wick Rotation* | **U** | a change of real slice |
| 61 | *The Conformal Anomaly* | **U** | a property of the determinant; the coefficient counts the fibre |
| 62 | *The Index Theorem* | **U** | the index density is the framework's invariant |
| 63 | *BRST Symmetry* | **C** | condition: a connection with a redundancy |
| 64 | *The Connection Path Integral* | **C** | condition: a connection |
| 65 | *Redundancy and the Information in the Orbit* | **C** | condition: a connection |

**Other aspects (4 entries, three of them new numbers)**

| no. | article | verdict | note |
|---|---|---|---|
| 66 | *The Spectral Triple* | **X** | an external programme read against the corpus's objects |
| 67 | *The Three Scales* | **X** | a cross-cutting essay on the chain's shape |
| 68 | *Ostrogradsky* | **X** | a prohibition the chain obeys, not a step |
| 58 | *Bosonization in Two Dimensions* | **I** | counted in the quantum section of §3; it now stands here |

**The distribution.**

| verdict | count | articles |
|---|---:|---|
| **U** | 31 | 1, 2, 4, 5, 8, 14, 15, 16, 17, 18, 22, 23, 24, 31, 32, 33, 34, 39, 43, 45, 46, 47, 48, 49, 52, 53, 54, 59, 60, 61, 62 |
| **U1** | 11 | 3, 6, 7, 20, 26, 27, 29, 50, 51, 56, 57 |
| **C** | 17 | 9, 10, 11, 12, 13, 19, 21, 28, 30, 35, 36, 41, 44, 55, 63, 64, 65 |
| **I** | 3 | 37, 40, 58 |
| **R** | 2 | 38, 42 |
| **X** | 4 | 25, 66, 67, 68 |
| **A** | 1 | 69 |
| **S** | **0** | — |

### 10.3 The findings of the second pass

**F1 — The Partition Function (19): the trace is the algebra's, not the module's. Verdict C.**

The article says, in its first paragraph, that $Z$ is *"written here with the scalar part in place of the matrix
trace $\operatorname{tr}\exp(-\beta H)$ that the standard text uses"*
(`the-partition-function-in-biquaternionic-form.md:11`), and it says what the replacement is at `:19` and again at
`:182`: *"twice the scalar part is the matrix trace of the $2\times2$ image"*. The identity is exact — on
$\mathbb{C}^{2}$. **It is not an identity on any other module.** The dictionary's *pairing* row says the matrix
rung's pairing is $\mathrm{Tr}$, and *The Matsubara Thermal Formalism* writes $Z=\mathrm{Tr}\exp(-\beta H)$ with no
factor at all (`the-matsubara-thermal-formalism-in-biquaternionic-form.md:5`). So the category holds both statements,
and the article that presents itself as *the* partition function is the two-dimensional one.

**The substitution test fails in the arithmetic and not in the structure.** A reader who carries
$2\,\mathrm{Sc}$ to the matrix rung gets a factor $2$ where the module wants $4$ — and $4$ only when the $4\times4$
is the algebra's $2\times2$ tensored with a two-dimensional copy index, which is a case and not the general one.

**Why the first pass missed it.** It read the article's honesty — *"in place of the matrix trace"* — as a scope
sentence. It is not: it is a statement about a $2\times2$ image, and it does not say which module the $Z$ belongs to.
The dictionary is what makes the gap visible, which is the first evidence that the instrument of §6 works. **The
menu carries the same slide**: its subsection comment calls the object *"the partition function as a trace"*
(`physics.md`, the comment above the entry), so a reader arrives expecting a trace over the rung and finds a trace
over $\mathbb{C}^{2}$.

**F2 — Quantum Thermodynamics (21): the same trace, and the entropy's ceiling. Verdict C.**

The article is explicit that *"the factor $2$ appears once, in the partition function, where it counts the two levels
of a single biquaternion"* (`quantum-thermodynamics-in-biquaternionic-form.md:13`), and that the maximally mixed
state has *"the entropy tends to $\log 2$, the maximum for a two-state system"* (`:212`). Both are true of the article's state
space, $\mathbb{B}_{\Psi}$. **The article's four-level case is a *product* of two independent qubits** (`:119`),
which is a different object from a state on a four-dimensional module: the product's entropy is a sum of two
$\log 2$'s, while a matrix-rung state's maximally mixed entropy is a single $\log 4$, and its off-diagonal
correlations have no product form. So the article's "four levels" illustrates additivity and does not instantiate
the rung.

**F3 — Spin Conservation and the Frenkel Condition (36): one quantifier too wide. Verdict C, unchanged.**

`spin-conservation-and-the-frenkel-condition.md:149`: *"it holds for every field with a non-zero flow and every
direction $\vec u_s$"*. Every display in the article is the **Dirac rotor's**, and the banner added in the pass says
so. A Proca field's word carries no rotor factor, so there is no $\vec u_s$ that is the image of a declared axis, and
the sentence as written promises the condition for a carrier the article's own banner excludes. **The repair is one
clause**: *every field whose word carries a rotor*. This is the only place in the 69 where an overclaim survives the
banner, and it is exactly the residue a banner leaves if the body is not re-read against it.

**F4 — The Local Entropy Current (31): checked, general, and general for a reason worth recording.**

`the-local-entropy-current.md:19` declares the current Hermitian and says the declaration is *"inherited by every
article of the category that writes an entropy inequality"*; `:58` shows that
$\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde Q)=\partial_{\imath}Q_{\imath}$ holds *"for every element and not
only for a Hermitian one"*, Hermiticity adding only the reality of the right-hand side. **The article is column-blind
and not by accident**: entropy is additive over the fibre, so its current is a base-valued four-vector at every
rung, and no internal index appears because none can. The substitution test passes trivially. **No action.** It is
recorded because a regulator that finds nothing should say where it looked.

**F5 — The dictionary's delivery mechanism is under-used: five articles link it, three name it without a link.**

The dictionary is the answer to the category's scalar default, and a scope sentence that says *"the other columns are
in the dictionary"* only works if the reader can reach it. **Links to it, counted:** *Noether's Theorem*, *The
Chemical Potential*, *The Equation of State*, *The Local Thermal State*, *The Two-Fluid Model* — five — plus the
menu. **Articles that name it as a bare noun:** *Hamiltonian Field Theory* (six times, including *"exactly the row
the dictionary calls the pairing"*, `hamiltonian-field-theory-in-biquaternionic-form.md:39`), *The Wigner Function*
(*"the dictionary's pressure row"*, `:183`), *Stress–Energy* (*"the dictionary's pairing row"*, `:21`).
**Three articles, one noun, no target.** This is a defect of the pass and not of the corpus, and it is the cheapest
thing in this section to fix — **and it has been fixed: §10.7 records the three links, after which ten articles of
the category link the dictionary and none names it bare.** **One near miss, recorded so it is not counted later:** *The LSZ Reduction Formula*
writes "the dictionary is complex-linear" (`:334`) and means the Clifford algebra's basis dictionary, not this one —
a false positive of the search, and the reason the count is three and not four.

### 10.4 The suggestions, in priority order

**All four are editorial and none changes a computation.** They are stated as suggestions because §10 is a review;
the precedent of §9 is that a later pass executes them one row at a time.

| P | no. | article | suggestion | cost |
|---|---|---|---|---|
| **P1** | 19 | *The Partition Function* | after the introduction, one paragraph and one display: the general statement is $Z=\mathrm{Tr}_{\mathcal M}\exp(-\beta H)$ on the rung's module; $2\,\mathrm{Sc}$ is that trace on $\mathbb{C}^{2}$, the algebra's own qubit; at the matrix rung the trace is over $\mathbb{C}^{4}$ and equals $4\,\mathrm{Sc}$ only when the $4\times4$ is the algebra's $2\times2$ times a two-dimensional copy index; cross-link the dictionary's *pairing* row and *The Matsubara Thermal Formalism*'s first paragraph. Then the article's own display reads as the two-dimensional case it is, and the title's promise is kept by the general statement rather than by the worked one. Also amend the menu's subsection comment, which calls it *"the partition function as a trace"* without saying whose | one paragraph, one display, six words in the menu; no computation changes |
| **P2** | 21 | *Quantum Thermodynamics* | one sentence in the first paragraph naming the state space as $\mathbb{B}_{\Psi}$ and the general statement as the trace over the rung's module; one clause in the summary that the $\log 2$ ceiling is $\log d$ with $d$ the module's dimension, and that the four-level case is a product of two qubits and not a state on a four-dimensional module | two clauses |
| **P3** | 36 | *Spin Conservation and the Frenkel Condition* | *"every field with a non-zero flow"* → *"every field whose word carries a rotor"* at `:149` | one clause |
| **P4** | 3, 7, 26 | *Hamiltonian*, *Stress–Energy*, *Wigner* | link the dictionary at the first bare mention — the three places F5 names | three links |

**All four were applied; §10.7 is the record.**

**What is not suggested, and why.** No move and no rewrite is owed by anything else in the 69. The three instances
are either where their rung lives or bannered (§9.2), the two **S** articles are now scoped examples with the generic
statement first, and the seventeen conditional articles declare their class. **A reader who disagrees with a verdict
has the evidence line for every non-U row in the table above, and the substitution test is stated so that it can be
re-run.**

**What the suggestions do not fix.** The matrix rung's thermodynamics, its Hamiltonian and its Wigner element are
named and not computed; §9.4 records that and §10 does not reopen it. **P1 and P2 make the matrix column's *thermal
trace* visible — they do not supply it.** The difference between the two statements is the difference between the
audit's job and the corpus's.

### 10.5 Verification of the second pass

**The inventory.** 69 slugs extracted from the menu's links in `## Biquaternion Universe Action` and matched to the
69 files of `articles_physics/`; none missing, none extra, none listed twice. The section counts are
6 + 9 + 4 + 20 + 2 + 24 + 4 = 69, and the four entries of *Other aspects* include no. 58, which §3 counts in the
quantum section.

**The links.** 748 menu targets resolve to files; 0 broken; 0 duplicates. Inbound links to the dictionary: five
articles plus the menu (F5).

**The delimiters.** Inline and block math is balanced in the 23 files the pass modified — the `$$` count is even and
the residual `$` count is even in each.

**The quotations.** Every finding above cites a file and a line, and each line was read from the file rather than
from a summary: F1 at `:11`, `:19`, `:182`; F2 at `:13`, `:119`, `:212`; F3 at `:149`; F4 at `:19`, `:58`; F5 by
search of the 69 files for the dictionary's slug and for the bare noun.

**The test, re-run on the three that changed.** No. 3 now parses at the Proca and matrix rungs for the transform, the
Hessian and the bracket, and fails only where the article says it fails (the $\mathrm{SU}(4)$ Hamiltonian). No. 26
now parses for the zeroth marginal at every rung — the element survives, the scalar extraction is the density — and
names the rank of the internal content at each. No. 27 now parses as a statement about the scalar column with a
relativistic bookkeeping, which is what it is. **The failures that remain are the ones the dictionary names as
obstructions, not the ones the pass introduced.**

### 10.6 The answer, in one paragraph

**The category is general in the sense it claims and not in a stronger one.** Of its 69 articles, 31 are universal,
11 are general statements with a labelled worked column, 17 are conditional over a declared class, 3 are instances
placed in their rung or bannered, 2 are records, 4 are cross-cutting and 1 is apparatus — and **none is a
carrier-specific construction standing in a general slot**, which is the defect the first pass found three of. What
remains is not a generality failure but a **labelling** failure in two thermal articles: the partition function and
quantum thermodynamics work the algebra's own two-dimensional state space and present it as the biquaternion one
(F1, F2), and one article keeps a quantifier its own banner has narrowed (F3). **Three paragraphs and three links
close the category's account of itself**; what they cannot close — the matrix rung's thermodynamics, Hamiltonian and
Wigner element — is research, is named in the dictionary's limits, and should be read as open rather than as
covered.
### 10.7 Applied: the Four Patches

**All four suggestions of §10.4 were executed.** They are editorial: no display, no number and no claim of the
corpus's physics changed. What changed is that two thermal articles now state the module their trace is taken on,
one article's quantifier now matches its own banner, and three articles that named the dictionary can now reach it.

| P | no. | file | change |
|---|---|---|---|
| **P1** | 19 | `the-partition-function-in-biquaternionic-form.md` | after the introduction, one paragraph and one display: $Z=\mathrm{Tr}_{\mathcal M}\exp(-\beta H)$ on the rung's module; $\mathrm{Tr}_{\mathcal M}=2\,\mathrm{Sc}$ at the two central rungs, with the factor two the trace of the identity on $\mathbb{C}^{2}$; at the matrix rung the trace is on $\mathbb{C}^{4}$ and equals $4\,\mathrm{Sc}$ only when the $4\times4$ is the algebra's $2\times2$ times a copy index; the ratio-of-dimensions warning and a pointer to the Matsubara article's column-free $Z$. Plus the menu's subsection comment, which called it "the partition function as a trace" without saying whose |
| **P2** | 21 | `quantum-thermodynamics-in-biquaternionic-form.md` | the state space named as $\mathbb{B}_{\Psi}$ in the paragraph that fixes the pairing, with the general statement the trace on the rung's module and the matrix rung declared out of scope; the $\log2$ ceiling stated as the $d=2$ case of $\log d$; the four-level example marked as a product of two qubits and not a state on a four-dimensional module |
| **P3** | 36 | `spin-conservation-and-the-frenkel-condition.md` | `:149`: *"every field with a non-zero flow"* → *"every field whose word carries a rotor and has a non-zero flow"*, so the sentence no longer promises a Proca rotor |
| **P4** | 3, 7, 26 | `hamiltonian-field-theory-…`, `stress-energy-conservation-laws-…`, `the-wigner-function-…` | the dictionary linked at the first bare mention in each: *"the Klein–Gordon column of the five in [The Rung Dictionary]"*, *"the pairing row of [The Rung Dictionary]"*, *"the pressure row of [The Rung Dictionary]"* |

**What the patches do to the verdicts.** Nothing: 19, 21 and 36 were **C** before and are **C** after, and that is
the correct outcome. **C is not a defect** (§2), and a conditional article that declares its condition is a finished
article of its kind. The four patches close the *action* column of those three rows and of F5; they do not move a
single row of the distribution in §10.2 — 31 / 11 / 17 / 3 / 2 / 4 / 1 with **S = 0**.

**What P1 and P2 do not do.** They do not compute the matrix rung's thermodynamics. The general trace is now
written; the matrix column's $Z$, its four partial densities and its off-diagonal correlations are still absent from
the corpus, exactly as §9.4 and §10.6 say. **The patches make the gap legible at the point where a reader meets it,
which is the most an audit can do to a gap it does not own.**

**Verification of the patch pass.**

- **Links.** Six files touched, all internal targets resolve; the menu's 748 targets still resolve with 0 broken and
  0 duplicates. **Ten** articles of the category now link the dictionary (five that did before, plus 19, 21, and
  P4's three), and none names it without a link — **F5 closed**.
- **Delimiters.** The inline and block math delimiters balance in each of the six files (even inline count, even block count).
- **The quantifier.** `grep` for *every field with a non-zero flow* returns nothing in the category; the consent
  sentence at 36 `:149` now carries its rotor condition.
- **The new display.** The general trace is written once, at 19, and instantiated twice (the article's own
  $\mathbb{C}^{2}$ case and the Matsubara reference); no third convention is introduced, and the two existing
  conventions are now related rather than left side by side.
- **Nothing else moved.** The distribution, the section counts (6 + 9 + 4 + 20 + 2 + 24 + 4 = 69) and the verdict of
  every other row are unchanged; the patch pass touched six files and appended this subsection.
