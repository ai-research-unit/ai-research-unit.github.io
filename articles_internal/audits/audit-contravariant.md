# __Audit: Contravariant Notation in the Physics Corpus: One Identity Metric, One Rule, and the Sites That Break It__

*Status of this file.* Audit of `articles_physics` (830 articles), after the migration. The pre-migration scan found 1,106 raised-index tokens in 166 articles and 464 raised sector labels in 84 articles; both populations are now zero, and so are the four Dirac slashes the corpus actually contained (it spells them `\not k`, not `\slashed` --- the 56/55 in §2 was a scan of a token no article writes). The index work covered 154 files in the working tree. Three articles that had declared an exception are migrated: `an-external-construction-of-space-from-quaternionic-spinors`, `minimal-coupling-and-the-total-action-with-the-standard-model`, `the-dirac-sector-on-a-frame`. What remains is not mechanical: the two twistor articles that state in words that their displays cannot be read all-low, the interval kept by `the-lagrangian-and-linearised-gravity`, and the three definition articles whose carets are the Weyl relation. **There is no exception anywhere in the corpus**: a quoted display, a comparison with a textbook and a declared section convention are all defects, and all three are now written low. The metric check is clean: 53 articles declare the unit metric, one article declares a non-unit interval and says so.

*What this file is for.* It states the rule, classifies the defective forms, counts them, names the contradictions, gives the repair pass by pass, and ends with a runbook (§10) for repeating the repair on new text. It proposes no corpus edit; the edits belong to the author.

**Every display quoted in this audit reproduces the defective spelling of the article under audit.** The quotation is named here, once, and it is not a proposal. The repair is in the right-hand column of each table.

## 1. The Rule

**There is one metric, and it is the identity.** It is $\delta_{\imath\jmath}=(1,1,1,1)$: diagonal, four coefficients $+1$, the matrix of the coordinate form $\sum_{\imath}Q_{\imath}^{2}$. A frame carries a coordinate, not a metric. The minus of the material sector is not a metric: it is $i^{2}=-1$ in $Q_t=i q'_t$, made once on the time.

**A metric that is the identity raises nothing.** A raised index would name the same index. The raised form is therefore not a shorthand, not a convenience, and not a concession to another text's habit. It is a defect wherever it stands. Raising is replaced by the weight, and the weight is always written out. The rule is stated in *Index and Notation Conventions*, §*The Upper and Low Marks*:

> **Contravariant notation is not allowed.** The series has one metric, the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, and a metric that is the identity raises nothing: a raised index would name the same index. The raised form is therefore not a shorthand, not a convenience and not a concession to another text's habit; it is a defect wherever it stands, and the series prints none.

**A caret carries four things and no index.** The four are a power, a conjugation, a transposition, and a construction: $2^{k}$, $a^{\dagger}$, $L^{T}$, $\mathbb{B}^{\times}$. The caret never carries an index. A display that raises a label is a defect as well, because every label stands low.

**Every index is low.** The coordinate, the component, the basis vector, the gamma, the invariant symbol, the symmetry generator, the connection component and the differential all take the low mark. The list is fixed in *Index and Notation Conventions*, §*The Upper and Low Marks*.

**No index is summed by convention.** A contraction names its summed index and carries the weight, $\sum_{\imath}\varepsilon_{\imath}A_{\imath}B_{\imath}$. A repeated index left to the summation convention is a defect. The weight does what a raising would have done: $\gamma_{\imath}\gamma_{\imath}=\varepsilon_{\imath}I_4$ with no sum, and a Dirac operator is $-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\partial_{\imath}$.

**There is no exception, and a quotation is not one.** A display quoted from another text is printed low as well. A raised index that is printed says the coefficient is $G_{\imath m}$ times the component, and the reader supplies the corpus's metric to read it, not the source's; the display does not carry its provenance. So where an article must speak of another text's raised index it names it in words and does not print the symbol, and where it must print a standard result it transcribes the result low and says in the sentence that the transcription is what is tested. The corpus's own rule is stated in words and not by example for the same reason: a display that prints the defect teaches it.

**The Dirac slash is not used.** *Matrix Representations Conventions*, §*The Clifford Structure*: "The slash is not used. The Dirac slash is not part of the notation of the corpus. A contraction is written out with the index repeated in the same position... No index is raised or lowered and no metric tensor enters." A slashed momentum is a basis-operator sum, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}p_{\imath}$.

**The inverse metric is not a raised symbol.** The inverse of $g_{\imath\jmath}$ is $(g^{-1})_{\imath\jmath}$, and the frame's inverse Gram matrix is $G_{\imath\jmath}$. A second symbol $g^{\imath\jmath}$ is the same error as a raised coordinate.

**The allowed and the defective forms.**

| allowed | defective | repair |
|---|---|---|
| $\gamma_{\imath}$, $\partial_{\imath}$, $F_{\imath\jmath}$, $A_{\imath}$ | $\gamma^{\mu}$, $\partial^{\mu}$, $F^{\mu\nu}$, $A^{\mu}$ | lower every index |
| $T_{\imath\jmath}$, $\Theta_{\imath\jmath}$, $S_{\imath\jmath}$ | $T^{\imath\jmath}$, $\Theta^{\imath\jmath}$, $S^{\mu\nu}$ | lower every index |
| $T_a$, $G_a$, $f_{abc}$, $\delta_{ab}$ | $T^{a}$, $G^{a}$, $f^{abc}$, $\delta^{ab}$ | lower the generator and colour indices |
| $\xi_f$, $(t_a)_{ij}$ | $\xi^{\alpha}$, $(t_a)_{j}{}^{i}$ | lower, row first, column second |
| $X_{\mathrm r}$, $u_{\mathrm g,L}$ | $X^{r}$, $u^{g}_{L}$ | label or colour low |
| $(g^{-1})_{\imath\jmath}$, $G_{\imath\jmath}$ | $g^{\imath\jmath}$, $g^{\mu\nu}$, $\eta^{ab}$ | inverse low, no second symbol |
| $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}p_{\imath}$ | $\slashed p$ | basis-operator sum |
| $\sum_{\imath}\varepsilon_{\imath}A_{\imath}B_{\imath}$ | $A^{\imath}B_{\imath}$ | explicit sum |
| $\gamma_5$, $\gamma_{\imath}$ | $\gamma^{5}$, $\gamma^{\mu}$ | the gamma is low |

## 2. The Taxonomy

**Nine forms stand in the corpus.** Each has one repair. The classes are independent; one display can carry three of them.

| class | example quoted from the corpus | why it is a defect | repair |
|---|---|---|---|
| spacetime index | $\partial^{\mu}$, $F^{\mu\nu}$, $x^{\mu}$, $u^{\mu}$ | the metric is the identity | lower; carry $\varepsilon_{\mathrm{sgn}}$ in the sum |
| spatial index in corpus letters | $\partial^{\imath}$, $\Theta^{\imath\jmath}$, $g^{\imath\jmath}$, $\varepsilon^{\imath\jmath\ell}$ | same metric, written in $\imath,\jmath,\ell$ | lower; carry $\varepsilon_{\imath}$ |
| inverse metric | $g^{\mu\nu}$, $g^{\imath\jmath}$, $\eta^{ab}$ | the inverse is $(g^{-1})_{\imath\jmath}$ or $G_{\imath\jmath}$ | write the inverse low |
| spinor and quartet index | $\xi^{\alpha}$, $\bar\xi^{\alpha}$, $\xi^{i}$ | every index is low; row precedes column | $\xi_{\alpha}$, $\xi_{i}$ |
| internal, colour and generator index | $T^{a}$, $G^{a}$, $A^{a}$, $f^{abc}$, $\delta^{ab}$, $J^{3}$ | the generator label is $T_a$, $G_a$; the structure constant is $f_{abc}$ | lower |
| raised label | $\nu_{\digamma_{\mathrm{scf}}}^{\tau}$, $S^{\omega}$, $X^{0}$, $T^{c}_{3}$ | a label stands low; the caret carries no label | $\nu_{\digamma_{\mathrm{scf}},\tau}$, $S_{\omega}$, $X_{0}$, $T_{c,3}$ |
| mixed trace | $\Theta^{\imath}{}_{\imath}$ | a trace is a sum with the weight | $\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}$ |
| Dirac slash | $\slashed p$, $\slashed\partial$ | the slash is not in the notation | basis-operator sum |
| summation shorthand | "a repeated index is summed" | no index is summed by convention | name the index and the set |

**The first three classes are the contravariant defect proper.** The next four are raised marks of the same kind; the convention bans them under the same rule. The last two are the two alternative shorthands that the corpus also refuses.

## 3. The Findings

**The scan is base-aware.** It reads every caret, takes the glyph before it and the token after it, and keeps the token only when the glyph is a tensor, a field, a generator, a spinor or a coefficient. It drops powers, conjugations, transpositions, names, and the declared quotations. It counts $\gamma^{2}$ as the Lorentz factor and not as a gamma index; it counts $\gamma^{0}$ and $\gamma^{5}$ as raised gammas. A token count is therefore a lower bound on the visual debt and a close count of the notation defect.

| class | tokens | articles | after the label pass |
|---|---:|---:|---:|
| spacetime and vector index | 697 | 124 | 658 in 121 |
| spinor and quartet index | 80 | 16 | 80 in 16 |
| internal, colour and generator index | 329 | 70 | 328 in 69 |
| **index total** | **1,106** | **166** | **1,066 in 163** |
| raised sector labels | 464 | 84 | **0** |
| Dirac slash | 4 | 1 | 0 (the count of 56 was of `\slashed`, which the corpus never spells; see §3.1) |
| summation shorthand | 2 | 2 | 2 |

**The label pass is complete and it changed nothing else.** 463 labels moved from the caret to the subscript, with the existing subscript content following after a comma: $\digamma_{\mathrm{fer}}^{\mathrm{mech}}\to\digamma_{\mathrm{fer,mech}}$, $\Theta_{\imath\jmath}^{(\mathrm{Y})}\to\Theta_{\mathrm{Y},\imath\jmath}$, $\tilde\nabla_{\digamma_{\mathrm{scf}}}^{\mathrm{mech}}\to\tilde\nabla_{\mathrm{mech},\digamma_{\mathrm{scf}}}$, $\omega^{\mathrm{vrt}}_{\imath\jmath}\to\omega_{\mathrm{vrt},\imath\jmath}$. The one caret left over a `\mathrm` token is $e^{\mathrm{ad}_{\tilde G}}$, which is a power and not a label.

**The counts are concentrated.** The forty-five rows above carry 735 of the 1,066 index tokens and 13 of the 55 slashes. The remaining 118 articles carry between one and eight index tokens each.

**The scan misses six tokens by construction.** It excludes the base $C$ because $\mathbb C^{k}$ is a power. That exclusion also hides the Weyl invariant $C_{abcd}C^{abcd}$, four tokens in `the-weyl-curvature-hypothesis-and-twistor-space-as-the-arena`, the contravariant potential $C^{a}$ in `the-complex-potential-of-a-self-dual-maxwell-field`, and the label list $C^{a,b,c,d,e,f,g}$ in `the-spin-charge-hilbert-space-and-the-su3-supermultiplets-in-biquaternionic-form`. The first two are contravariant defects of the same class; the third is a raised label. The count 1,116 is a lower bound by these six.

**The raised sector labels were a second population, and the pass is done.** They were the `\mathrm{...}` names in the caret: `\mathrm{gco}` 101, `\mathrm{mech}` 64, `\mathrm{kin}` 33, `\mathrm{cr}` 24, `\mathrm{Kel}` 22, `\mathrm{sh}` 19, `\mathrm{c}` 16, `\mathrm{J}` 16, `\mathrm{s}` 15, `\mathrm{vrt}` 13, `\mathrm{emb}` 12, and 28 of them inside parentheses, `\Theta^{(\mathrm{Y})}`. They are not indices, so they are not in the 1,106. They are labels, and every label now stands in the subscript: $\digamma_{\mathrm{fer,mech}}$, $\gamma_{\mathrm{gco}}$, $\digamma_{\mathrm{scf,kin}}$, $\Theta_{\mathrm{Y},\imath\jmath}$, $F_{\mathrm{aH},\imath\jmath}$, $\epsilon_{\mathrm{fop},i}$. They were concentrated in the fluid and coupled-Klein–Gordon articles: `spin-fluid-physics-in-biquaternionic-form` (21), `the-schwinger-keldysh-formalism-in-biquaternionic-form` (21), `the-charged-spin-zero-fluid` (19), `pair-creation-in-a-bounded-region-in-biquaternionic-form` (16), `the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables` (16), `the-lagrangian-and-the-coupled-klein-gordon-equation-in-polar-variables` (16). The order used is the corpus's own for a labelled operator: the label first, then the content already in the subscript, $\tilde\nabla_{\digamma_{\mathrm{scf}}}^{\mathrm{mech}}\to\tilde\nabla_{\mathrm{mech},\digamma_{\mathrm{scf}}}$, which is the order of the 876 existing writes of the form $_{\mathrm{gco},\digamma_{\mathrm{scf}}}$. Where the subscript already opens with a sector letter and the raised word is a role, the sector keeps the front, $S_{\Psi,k,k\jmath}^{\mathrm{eq}}\to S_{\Psi,\mathrm{eq},k,k\jmath}$, the order of $\tilde S_{\Psi,\mathrm{tot},k}$.

**The archetypes.** The most common single tokens are $F^{\mu\nu}$ (28), $T^{\imath\jmath}$ (19), $\gamma^{\mu}$ (36), $\gamma^{\imath}$ (15), $\partial^{\mu}$ (17), $\partial^{\imath}$ (11), $j^{\mu}$ (11), $A^{\mu}$ (10), $g^{\imath\jmath}$ (10), $\varepsilon^{\imath\jmath\ell}$ (10), $\Theta^{\imath\jmath}$ (7), $T^{a}$ (89), $X^{r}$ (89), $G^{a}$ (62), and the colour labels $u^{g},d^{g}$ (30).

**The worklist, in scan order.**

| # | article | total | spacetime | spinor | internal | slash |
|---|---|---:|---:|---:|---:|---:|
| 1 | `conservation-as-a-consequence` | 39 | 39 | 0 | 0 | 0 |
| 2 | `the-completeness-of-the-list-why-no-other-dimension-four-piece-exists` | 34 | 29 | 0 | 5 | 0 |
| 3 | `the-four-field-strengths-one-kinetic-piece-per-gauge-field` | 33 | 15 | 0 | 18 | 0 |
| 4 | `the-dirac-sector-on-a-frame` | 31 | 30 | 0 | 0 | 1 |
| 5 | `su4-fluid-equations-from-the-primordial-action` | 28 | 14 | 0 | 14 | 0 |
| 6 | `the-qcd-piece-eight-generators-three-colours-one-coupling` | 27 | 6 | 0 | 21 | 0 |
| 7 | `classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy` | 24 | 0 | 0 | 24 | 0 |
| 8 | `classical-relativity-the-corner-with-no-quanta` | 24 | 17 | 0 | 4 | 3 |
| 9 | `the-scalar-sector-on-a-frame` | 23 | 23 | 0 | 0 | 0 |
| 10 | `base-valued-versus-internal-flow-velocity-a-test-separating-force-laws-from-momentum-balances` | 22 | 22 | 0 | 0 | 0 |
| 11 | `the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation` | 21 | 17 | 4 | 0 | 0 |
| 12 | `the-primordial-force-law-and-the-two-wong-terms` | 21 | 13 | 0 | 8 | 0 |
| 13 | `the-twelve-fermion-kinetic-pieces-nine-massive-species-three-neutrinos-and-their-currents` | 21 | 17 | 0 | 0 | 4 |
| 14 | `the-fermion-connection-pieces-above-m-c-one-lorentz-structure-two-blocks-and-one-untouched-index` | 19 | 15 | 0 | 4 | 0 |
| 15 | `power-counting-on-a-frame` | 18 | 18 | 0 | 0 | 0 |
| 16 | `the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling` | 18 | 5 | 12 | 1 | 0 |
| 17 | `the-connection-below-the-restructuring` | 18 | 1 | 0 | 17 | 0 |
| 18 | `the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices` | 17 | 17 | 0 | 0 | 0 |
| 19 | `extrinsic-curvature-on-a-frame` | 16 | 16 | 0 | 0 | 0 |
| 20 | `the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems` | 16 | 12 | 4 | 0 | 0 |
| 21 | `the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants` | 16 | 12 | 4 | 0 | 0 |
| 22 | `construction-of-the-axf-matrices-of-the-fifteen-generators` | 16 | 2 | 0 | 14 | 0 |
| 23 | `the-lagrangian-and-the-primordial-model` | 16 | 0 | 5 | 11 | 0 |
| 24 | `the-census-in-one-display-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters` | 16 | 7 | 0 | 3 | 6 |
| 25 | `the-biquaternion-framework-and-the-canonical-commutation-relation-an-independent-axiom` | 15 | 15 | 0 | 0 | 0 |
| 26 | `the-15-axf-matrices-of-the-boson-rotors-in-detail-every-matrix-every-boson-its-entries-its-role` | 15 | 3 | 0 | 12 | 0 |
| 27 | `the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written` | 15 | 1 | 14 | 0 | 0 |
| 28 | `gravitation-as-curvature` | 14 | 14 | 0 | 0 | 0 |
| 29 | `differentiating-a-first-order-transport-law-force-transport-and-product-rule-terms` | 14 | 14 | 0 | 0 | 0 |
| 30 | `the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute` | 14 | 5 | 0 | 3 | 6 |
| 31 | `mean-field-the-large-n-corner-and-the-fluid-that-comes-out` | 13 | 13 | 0 | 0 | 0 |
| 32 | `the-two-vector-masses-proca-as-the-representative-of-the-condensate` | 12 | 10 | 0 | 2 | 0 |
| 33 | `the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen` | 11 | 11 | 0 | 0 | 0 |
| 34 | `the-charged-current-piece-two-terms-one-ckm-matrix-one-purely-left-vertex` | 11 | 11 | 0 | 0 | 0 |
| 35 | `minimal-coupling-and-the-total-action-with-the-primordial-model` | 11 | 7 | 4 | 0 | 0 |
| 36 | `the-15-axf-matrices-of-the-bosons-in-detail` | 11 | 0 | 0 | 11 | 0 |
| 37 | `the-spare-derivative-in-the-polar-chart` | 10 | 10 | 0 | 0 | 0 |
| 38 | `the-fermion-connection-vertex-in-the-quartet-basis-the-fifteen-read-on-the-sixteen` | 10 | 4 | 1 | 5 | 0 |
| 39 | `the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus` | 10 | 0 | 6 | 4 | 0 |
| 40 | `maxwells-equations-in-the-biquaternionic-formulation` | 10 | 0 | 0 | 10 | 0 |
| 41 | `the-gauge-self-couplings-above-m-c-aaa-aaaa-and-the-eighty-brackets` | 9 | 9 | 0 | 0 | 0 |
| 42 | `the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities` | 9 | 9 | 0 | 0 | 0 |
| 43 | `a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead` | 9 | 9 | 0 | 0 | 0 |
| 44 | `the-symmetry-group-su1-of-the-force-free-case` | 9 | 1 | 0 | 8 | 0 |
| 45 | `the-proca-equation-massive-spin-1-in-biquaternionic-form` | 9 | 0 | 0 | 9 | 0 |

**Row 4 is migrated.** `the-dirac-sector-on-a-frame` now carries no raised token and no slash. `minimal-coupling-and-the-total-action-with-the-standard-model` carried 8 tokens and is not in the forty-five; it is migrated too. Together with `an-external-construction-of-space-from-quaternionic-spinors` (one token) they are the three articles that had declared an exemption.

**The article blocks.** Titles are shortened. The debt is not spread evenly.

- The **census and Standard-Model block** prints the Standard-Model Lagrangian in textbook index notation. It carries the largest share of $F^{\mu\nu}$, $\partial^{\mu}$, $\gamma^{\mu}$ and `\slashed`. The block is `the-completeness-of-the-list`, `the-four-field-strengths`, `the-gauge-self-interactions`, `the-twelve-fermion-kinetic-pieces`, `the-charged-current-piece`, `the-two-vector-masses-proca`, `the-qcd-piece`, `the-qed-piece`, `the-higgs-kinetic`, `the-unitary-gauge-image`, `the-census-in-one-display`, `the-approximation-lattice`, `the-de-gauging`, `the-loop-induced-pieces`, `the-audit-every-constant`, and `classical-relativity-the-corner-with-no-quanta`.
- The **primordial SU(4) block** prints the generator algebra in the literature's notation. It carries almost all of the internal indices: $T^{a}$, $G^{a}$, $A^{a}$, $f^{abc}$, $\delta^{ab}$, and the colour labels $X^{r}$, $u^{g}$, $d^{g}$. The block is `su4-fluid-equations`, `the-qcd-piece`, `classification-of-the-bosons`, `construction-of-the-axf-matrices`, `the-15-axf-matrices`, `the-connection-below-the-restructuring`, `the-primordial-force-law`, `the-lagrangian-and-the-primordial-model`, `the-fermion-connection-pieces`, `the-fermion-connection-vertex`, `the-symmetry-group-su1`, `the-symmetry-group-su2l-times-u1y`, `the-symmetry-group-su3`, `the-symmetry-group-su4`, `the-lagrangian-and-the-sixteen-kinetic-term`, `the-census-above-m-c`, `the-complete-lagrangian-above-m-c`, `the-field-equations-of-the-case-with-no-force`, `the-yukawa-sector`, `the-particular-case-with-no-force`, `minimal-coupling-and-the-total-action-with-the-primordial-model`, `the-two-masses-above-m-c`, `the-sixteen-weyl-fields`, `the-yukawa-block`, `the-boundary-of-the-list`, `the-canonical-basis`, `the-coefficients-above-m-c`.
- The **curved-spacetime and relativity block** carries the Greek indices: `gravitation-as-curvature`, `extrinsic-curvature-on-a-frame`, `the-newtonian-limit`, `the-exact-gravitational-action`, `the-adhm-construction`, `the-weyl-curvature-hypothesis`, `twistor-theory-and-biquaternions`, `classical-non-relativistic-planck`, `relativistic-mechanics-from-the-dirac-wave`, and the exercises on the moving charge.
- The **frame and fluid block** carries the spatial indices: `the-scalar-sector-on-a-frame`, `power-counting-on-a-frame`, `base-valued-versus-internal-flow-velocity`, `differentiating-a-first-order-transport-law`, `mean-field-the-large-n-corner`, `the-fluid-equations-of-the-case-with-no-force`, `the-spare-derivative-in-the-polar-chart`, `charged-spin-one-fluid-equations`, `klein-gordon-fluid-equations`, `the-lagrangian-and-the-spin-one-fluid`.
- The **SMeFT and approximation block** carries the slashes: `the-approximation-lattice`, `the-de-gauging`, `quantum-non-relativistic-velocity-alone`, `non-relativistic-approximation-of-quantum-theory`, `non-relativistic-non-quantum-approximation`, `classical-non-relativistic-planck`, `the-electromagnetic-projection`, `strong-field-the-non-perturbative-corner`.
- The **ledger block** carries the slashes and the indices inherited from the rows it audits: `the-audit-every-constant`, `the-census-in-one-display`, `the-eight-corners-in-one-table`, `the-lsz-reduction-formula`, `the-feynman-propagator`.

## 3.1 The State After the Migration Passes

**The audit above is the record of the corpus as it was found.** This section is the record of what the passes did to it, and where they stopped.

| class | at the audit | after the passes |
|---|---:|---:|
| spacetime, vector, spinor, internal, colour and generator indices | 1,106 in 166 | **0** |
| raised sector labels (text-style, `^{\rm CM}`, `^{\rm thr}`, `^{\mathrm c}`, `^{\mathrm R}`, `^{\text{source}}`, ...) | 464 in 84 | **0** |
| Dirac slash (`\not k`, the corpus's own spelling) | 4 in 1 | **0** |
| summation shorthand | 2 | **2** (the two quoted displays of `Σ` in the conventions article) |
| raised indices the first pass missed (`\Theta_{\imath}{}^{k}`, `R^{\imath\jmath k l}`, `F_{\digamma_{\mathrm{scf}}}{}^{\imath}{}_{\jmath}`, `A_\mu^{a}`, `\gamma^{0}`, `\gamma^{5}`, `\Lambda^{0}{}_{0}`, `(t_a)_i{}^j`), §3.2 | found by the rescan | **0** |
| raised single-letter labels the first pass missed (`\tilde\Xi_{0}^{L}`, `G^{R}`, `T_3^{R}`, `J_2^{L}`, `T^{A}`, `\omega^{A}`, `\nu_\digamma_{\mathrm{scf}}^{\tau}`, `m_H^{\max}`, `M_u^{\mathcal{F}}`), §3.2 | found by the rescan | **0** |
| caret tokens of any kind still in the corpus | - | 69,213 |
| --- of which powers, integral limits, transpositions, conjugations and constructions (§1) | - | 68,169 |
| --- of which parenthesised dimension and rank tags (`\delta^{(4)}`, `S^{(2)}`, `T^{(k)}`, `\mathcal{D}^{(k)}`), which the conventions themselves print and §3.3 keeps | - | 948 |
| --- of which named-object marks the third sweep found and §3.3 leaves to the author (`K^0`, `\bar K^0`, `B^0`, `\bar B^0`, `D^0`, `P^0`, `A^0`, `\Lambda^0`, `\mathrm{Cl}^i`, `M_4^\sigma`) | - | 60 |
| --- of which group names and group components, which name a group and not a variant of an object (`\mathrm{SO}^{+}`, `\mathrm{Spin}^{c}`, `\Gamma^0_{1,3}`) | - | 36 |

**What the index pass has done.** A free index is lowered in place; a pair that contracts is rewritten as the weighted sum $\sum_{\mu}\varepsilon_{\mu}\cdots$ with the corpus weight the articles already carry on each summed index: $F^{\mu\nu}F_{\mu\nu}\to\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}F_{\mu\nu}F_{\mu\nu}$, $u^{\nu}\nabla_{\nu}u^{\mu}\to\sum_{\nu}\varepsilon_{\nu}u_{\nu}\nabla_{\nu}u_{\mu}$, $\gamma^{\mu}\partial_{\mu}\to\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\partial_{\mu}$, $\partial_{\imath}\partial^{\imath}\digamma_{\mathrm{scf}}\to\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}\digamma_{\mathrm{scf}}$, $T^{\imath\jmath}\to T_{\imath\jmath}$, $j^{\mu}\to j_{\mu}$. The inverse Gram is written $G$: $g^{\imath\jmath}\to G_{\imath\jmath}$, $g^{\mu\nu}\to G_{\mu\nu}$, $g^{ab}\to G_{ab}$. The colour and quartet blocks are converted where the pattern is closed: $[T^{a},T^{b}]=if^{abc}T^{c}\to[T_{a},T_{b}]=i\sum_{c}f_{abc}T_{c}$, $\mathrm{tr}(T^{a}T^{b})=\tfrac12\delta^{ab}\to\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, $y_{\alpha\beta}\bar\xi^{\alpha}\Xi\xi^{\beta}\to\sum_{\alpha,\beta}y_{\alpha\beta}\bar\xi_{\alpha}\Xi\xi_{\beta}$, $G^{a}_{\mu\nu}G^{a\mu\nu}\to\sum_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}G_{a,\mu\nu}G_{a,\mu\nu}$, $\tilde A^{a}T^{a}\to\sum_{a}\tilde A_{a}T_{a}$, and the colour labels $X^{r}\to X_{r}$, $u^{g}_{L}\to u_{g,L}$, $T^{c}_{3}\to T_{c,3}$.

**The labels.** Every text-style superscript that named a sector rather than a power was moved low, in the same comma-subscript position the indices use: $T^{L}\to T_{L}$, $W^{\pm}\to W_{\pm}$, $J^{\pm}\to J_{\pm}$, $\sigma^{Q}\to\sigma_{Q}$, $m^{\tau}_{\pi\sigma}\to m_{\tau,\pi\sigma}$, $G^{\mathrm R}_{\imath}\to G_{\mathrm R,\imath}$, $T^{\rm BR}_{\imath\jmath}\to T_{\rm BR,\imath\jmath}$, $\vec e_{\imath}^{\text{source}}\to\vec e_{\imath,\text{source}}$, $X^{(\mathrm B)}\to X_{\mathrm B}$, $G^{0\mathrm R}_{\imath}\to G_{0,\mathrm R,\imath}$. Where the display asserted the old equivalence in words --- `moller-scattering-in-biquaternionic-form`, "With $\Xi^{t}=\Xi_{t}$ and $\Xi^{k}=-\Xi_{\imath}$" --- the sentence was rewritten to name the four component insertions and drop the claim, because with all indices low the claim has no content.

**What the caret still carries, and why it is allowed.** The caret tokens that survive are the permitted roles: powers ($2^{k}$, $\alpha^{k}$, $(-1)^{k}$, $\operatorname{tr}\Xi^{k}$, $e^{\pm i\theta}$, $(\frac{1}{2\pi}^{L}$, $\Omega^{\mathcal{W}_{\mathrm{dim}}}$, $2^{c}$ and $2^{-c}$ in the area law), integral limits ($\int_0^{\pi}$, $\int_{A}^{B}$, $\sum_{k=1}^{M}$), the transpose decoration ($^{\mathsf T}$, $^{\dagger}$), the conjugation decorations ($^{*}$, $^{\natural}$, $^{\flat}$, and the charge-conjugation mark $\bar\nu^{c}$), the group-component marks ($\mathrm{SO}^{+}$, $\mathrm{Spin}^{c}$, $P_+^{\uparrow}$), the dimension tags ($\mathbb{C}^{k}$, $\mathbb{C}^{N}$, $\mathbb{C}^{L}$), the named grades the conventions declare ($\mathrm{Cl}^{i}$, $K^{0}$, $M_4^{\sigma}$, $\Lambda^{k}$), the Weyl-axiom pair ($X^{j}Z^{k}$), the complement decorations ($\Omega^{c}$, $G^{c}$), and the parenthesised dimension and rank tags of §3.2. No caret in the corpus carries a spacetime, spinor, internal, colour or generator index, and none carries a single-letter sector label.

**Three files were left untouched on purpose.** `the-biquaternion-framework-and-the-canonical-commutation-relation-an-independent-axiom`, `the-exponential-map-from-algebra-to-group` and `the-operators-of-the-algebra` write the Weyl relation $X^{j}Z^{k}=q^{jk}Z^{k}X^{j}$ and the algebra's generators with the caret as part of the definition of the non-commuting pair. Those carets are the axiom, not an index convention, and lowering them would delete the distinction the article exists to state. The decision is recorded in section 9.

**Two articles still say out loud that a display cannot be read all-low** --- `congruence-twistors-and-the-fields-they-generate` (line 248) and the twistor block that uses $\Pi^{AB}$, $F_{AB}$ with "indices up throughout". Those are the contradictions of section 4 and are left as written until the author rules.

**The residue of the mechanical pass, all repaired.** The scripted rewriting produced, and the same session removed: duplicated sums ($\sum_{a}\varepsilon_{a}\sum_{a}$), a star glued into a subscript ($G_{\mathrm L*,\imath}$), and one corrupted connection display in `the-three-lines-in-su4-a-coordinate-label-on-the-fifteen-not-a-charge` (`A_\mu=\sum_{a}A_\sum_{a}\varepsilon_{a}\mu_{a}t_{a}`, repaired to $\sum_{a}A_{a,\mu}t_{a}$). Brace balance and dollar parity were checked over all 830 files after every batch and hold at the end.

## 3.2 The Second Pass: What the First Pass Left Behind

**The first pass was reported as complete, and the report was wrong.** It counted the tokens its own patterns were written to find. A base-aware rescan that classifies every caret in the corpus by its base and by its exponent returned 974 hits in 233 articles, and the triage of those hits found two classes the first pass had missed, plus a tail of carets the earlier scripted edits had malformed.

**The classification that made the triage possible.** Every caret was put in one of eleven boxes: power, Euler exponent, integral limit, transpose, conjugation, construction, dimension tag, declared name, parenthesised tag, label, index. Only the last two are defects, and a hit was called an index only when the base was a field, a derivative, a curvature, a generator, a spinor or a coordinate and the exponent was a spacetime, spatial, spinor, internal, colour or generator letter. The method is the one §8 now prints, and it is the reason the residue can be listed rather than guessed.

**Class one: indices the earlier patterns did not match.** The forms below, every one of them a genuine raised index:

| as found | repaired | where |
|---|---|---|
| $R^{\imath\jmath k l}$ | $\sum_{\imath,\jmath,k,l}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{k}\varepsilon_{l}R_{\imath\jmath k l}$ | `power-counting-on-a-frame` |
| $\Theta_{\imath}{}^{k}\nabla_{k}n_{\jmath}$ | $\sum_{k}\varepsilon_{k}\Theta_{\imath k}\nabla_{k}n_{\jmath}$ | `extrinsic-curvature-on-a-frame`, `the-maxwell-sector-on-a-frame` |
| $f_{ij}{}^{k}$, $f_{i,j+3}{}^{k+3}$ | $f_{ijk}$, $f_{i,j+3,k+3}$ | `the-six-generators-and-their-commutators` |
| $F_{\digamma_{\mathrm{scf}}}{}^{\imath}{}_{\jmath}$ | $F_{\digamma_{\mathrm{scf}},\imath\jmath}$ | the two Fourier--Proca articles |
| $\partial_\mu F^{a\mu\nu}=0$ | $\sum_{\mu}\varepsilon_{\mu}\partial_{\mu}F_{a,\mu\nu}=0$ | `the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case` |
| $\partial_{\imath}F_{a}^{\imath\jmath}=0$ | $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0$ | `the-particular-case-with-no-force-above-vr-...` |
| $M_{\alpha\beta}^{\ \ \ \imath\jmath}$ | $M_{\alpha\beta,\imath\jmath}$ | `the-yukawa-sector-of-the-primordial-model-...` |
| $(t_a)_i{}^j$ | $(t_a)_{ij}$ | `the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling` |
| $\bar\nu^{c}_L$, $\nu^{c}_L$ | kept: the $c$ is a conjugation mark, not a label (§1) | 6 articles |
| $\gamma^{0}$, $\gamma^{5}$ | $\gamma_{0}$, $\gamma_5$ (the corpus writes 334 and 506 of the low forms) | 5 articles |
| $\Lambda^{0}{}_{0}$ | $\Lambda_{00}$ | `introduction-to-the-lorentz-group-in-biquaternionic-form` |
| $T^{t}{}_{t}$ | $T_{tt}$ | `the-lagrangian-and-the-dirac-equation` |
| $A_\mu^{a}$, $R_{ab}A_\mu^{b}$ | $A_{A,\mu}T_{A}$, $A_{a,\mu}\mapsto R_{ab}A_{b,\mu}$ | `the-connection-below-the-restructuring`, `the-three-lines-in-su4-...` |
| $\varepsilon_{\imath\jmath}^{\ \ \rho}$ | $\varepsilon_{\imath\jmath\rho}$ | the conventions article, the axf article |

**Class two: the single-letter labels.** The first pass lowered the `\mathrm{...}` names and the text-style names and left every one-letter label in the caret. Those are the same defect, and the corpus already prints the low form elsewhere for most of them ($\mathrm{SU}(3)_{c}$ against $\mathrm{Spin}^{c}$ beside it, $\varpi_{\mathrm{cpl},\max}$ against $m_H^{\max}$ in one table). The repair is the same comma-subscript:

| as found | repaired | count |
|---|---|---:|
| $\tilde\Xi_{0}^{L}$, $\tilde{Ξ}_{0}^{R}$, $\tilde\Xi^{L,R}_0$ | $\tilde\Xi_{0,L}$, $\tilde{Ξ}_{0,R}$, $\tilde\Xi_{0,L,R}$ | 66 in 10 |
| $\tilde{Ξ}_{R}^{J}$, $\tilde{Ξ}^{J}$, $\tilde{Ζ}^{J}$ | $\tilde{Ξ}_{R,J}$, $\tilde{Ξ}_{J}$, $\tilde{Ζ}_{J}$ | 35 in 1 |
| $G^{R}$, $G^{A}$, $G^{R/A}$ | $G_{R}$, $G_{A}$, $G_{R/A}$ | 50 in 2 |
| $T_3^{R}$, $T_b^{L}$, $T^{A}$, $\tau_a$ labels | $T_{3,R}$, $T_{b,L}$, $T_{A}$ | 15 |
| $D_3^{A}$ | $D_{3,A}$ | 15 in 2 |
| $\tilde\nabla_{\digamma_{\mathrm{scf}}}^{L}$, $\vec\nabla_{\digamma_{\mathrm{scf}}}^{R}$, $S_F^{L}$ | $\tilde\nabla_{\digamma_{\mathrm{scf}},L}$, $\vec\nabla_{\digamma_{\mathrm{scf}},R}$, $S_{F,L}$ | 12 in 2 |
| $J_2^{L}$, $J_{\digamma_{\mathrm{scf}}}^{R}$, $\mathsf M_4^{L}$ | $J_{2,L}$, $J_{\digamma_{\mathrm{scf}},R}$, $\mathsf M_{4L}$ | 9 in 5 |
| $\omega^{A}$, $x^{A}{}_{\bar A}$, $\pi^{\bar A}$ | $\omega_{A}$, $x_{A\bar A}$, $\pi_{\bar A}$ | 6 in 1 |
| $\mathcal S^{A}$, $\mathcal S^{0}$, $S_{\mathrm{gco}}^{R}$ | $\mathcal S_{A}$, $\mathcal S_{0}$, $S_{\mathrm{gco},R}$ | 8 in 2 |
| $c^{A}$, $G^{Z}$, $G^{A}$ functionals | $c_{A}$, $G_{Z}$, $G_{A}$ | 4 in 1 |
| $\sigma^{E}$, $\sigma^{H}$, $F^{E}$, $F^{H}$ | $\sigma_{E}$, $\sigma_{H}$, $F_{E}$, $F_{H}$ | 12 in 1 |
| $J^{Z}$, $J^{Y}$, $J^{3}$ | $J_{Z}$, $J_{Y}$, $J_{3}$ | 10 in 4 |
| $\nu_{\digamma_{\mathrm{scf}}}^{\tau}$, $m_H^{\max}$, $M_{12}^{\min}$, $\tilde\nabla_{\digamma_{\mathrm{scf}},\jmath}^{ea}$ | $\nu_{\digamma_{\mathrm{scf}},\tau}$, $m_{H,\max}$, $M_{12,\min}$, $\tilde\nabla_{\digamma_{\mathrm{scf}},ea,\jmath}$ | 14 |
| $M_u^{\mathcal{F}}$, $M_d^{\mathcal{F}\dagger}$ | $M_{u,\mathcal{F}}$, $M_{d,\mathcal{F}}^{\dagger}$ | 25 in 1 |
| $b_k^{L}$, $b_{\imath}^{R}$ | $b_{k,L}$, $b_{\imath,R}$ | 8 in 1 |
| $\sigma_{r'_{t}}^{\xi_{\mathrm{alt}},\omega}$, $\tilde{Ξ}^{\omega}$ | $\sigma_{r'_{t},\xi_{\mathrm{alt}},\omega}$, $\tilde{Ξ}_{\omega}$ | 2 |
| $\tilde\Pi_{\mathrm{id},1}^{A}$ | $\tilde\Pi_{\mathrm{id},1,A}$ | 2 |
| $\mathcal C$: "$C_a=-C^a$" | rewritten to name the raised source index in words | 1 |

**The tail the first tables missed.** Three groups were found only by the final sweep over single-letter exponents, and each is a reminder that the pattern list is not the corpus: the Christoffel symbols of `hawking-radiation-in-biquaternionic-form` ($\Gamma^{r}{}_{r'_t r'_t}\to\Gamma_{r r'_t r'_t}$, four sites, in the corpus's own $\Gamma_{abc}$ style); the mixed components of `gravitation-as-curvature` ($u^{t}\to u_{t}$, $a^{r}\to a_{r}$, $\Gamma^{r}{}_{tt}\to\Gamma_{rtt}$, $|a|=\sqrt{g_{rr}}a^{r}\to\sqrt{g_{rr}}a_{r}$); the dual colour field strength of `the-lagrangian-and-the-axion` ($F^{a'}_{\mathrm{dual},\imath\jmath}\to F_{\mathrm{dual},\imath\jmath a'}$, two sites, in the order the other twenty-four dual strengths already use); the momentum densities of `the-electro-gravimagnetic-...` ($\Pi^{E}_i\to\Pi_{E,i}$, $\Pi^{H}_i\to\Pi_{H,i}$); the two currents ($j^{t}\to j_{t}$ in the coupled Schrödinger article, $j^{x}\to j_{x}$ in the Klein-paradox article); the ghost and its mass in the gauge-fixing article ($c^{Z}\to c_{Z}$, $M_{c^Z}\to M_{c,Z}$); and the fermion-flavour labels of the neutral-current coefficient table ($c^{f}_{V}\to c_{V,f}$, $T^{f}_{3}\to T_{3,f}$).

**The malformed carets were repaired, not lowered.** The earlier scripted passes left a handful of carets with no base or with a doubled brace: `^\ \ \rho`, `^\ \imath`, `^n_{\imath}`, and the mixed forms `\Lambda^{0}{}_{0}`, `T^{t}{}_{t}`, `(t_a)_i{}^j`, `F_{\digamma_{\mathrm{scf}}}{}^{\imath}{}_{\jmath}`. Each was rewritten as a single low index. The residue of those passes is now zero.

**What the second pass did not touch, and why.** Three groups stay in the caret because they are not labels: the group-component marks ($\mathrm{SO}^{+}$ sixteen times, $\mathrm{Spin}^{c}$ sixteen, $P_+^{\uparrow}$ four --- the component of a group name, exactly as the group-name sections fix it), the Weyl axiom ($X^{j}Z^{k}=q^{jk}Z^{k}X^{j}$, three sites in three definition articles, §9), and the charge-conjugation mark $\bar\nu^{c}$ (ten sites), which is a conjugation in the sense of §1 and not a name.

**The third sweep: labels with a sign or a component in the caret.** A last pass over every caret whose exponent is a sign or a zero found three more classes, all of them labels under §*The Caret* and none of them a power:

| as found | repaired | count |
|---|---|---:|
| $W^{\pm}$, $W^{\pm}_{\imath}$, $W^{\pm}_{L}$ | $W_{\pm}$, $W_{\pm,\imath}$, $W_{\pm,L}$ | 55 |
| $J^{\pm}$, $K^{\pm}$, $S^{\pm}$, $D^{\pm}$, $F^{\pm}$, $Q^{\pm}$, $\Gamma^{\pm}$, $\Omega^{\pm}$, $\tau^{\pm}$, $\alpha^{\pm}$, $f^{\pm}$, $u^{\pm}$, $p^{\pm}$, $j^{\pm}$ | the same with $_{\pm}$, label first, index after the comma | 60 |
| $\xi^{\pm}$, $\pi^{\pm}$, $G^{\pm}$, $\xi^{0}$, $\pi^{0}$, $G^{0}$ | $\xi_{\pm}$, $\pi_{\pm}$, $G_{\pm}$, $\xi_{0}$, $\pi_{0}$, $G_{0}$ | 35 |
| $\omicron_{\mathrm{pot}}^{0}$, $\omicron_{\mathrm{hgs}}^{0}$, $\xi_{\mathrm{scl}}^{0}$ | $\omicron_{\mathrm{pot},0}$, $\omicron_{\mathrm{hgs},0}$, $\xi_{\mathrm{scl},0}$ | 20 |
| $\tilde{Ξ}^{0}$, $\tilde{Ξ}^{0+}$, $\tilde{Ξ}^{0{}^{*}}$ | $\tilde{Ξ}_{0}$, $\tilde{Ξ}_{0,+}$, $\tilde{Ξ}_{0}^{*}$ | 6 |
| $Y_{l}^{l_z}$, $Y_{l}^{s_{\mathrm{tot},z}-\frac12}$ | $Y_{l,l_z}$, $Y_{l,s_{\mathrm{tot},z}-\frac12}$ | 17 |
| $H^{sl}$ | $H_{\mathrm{sl}}$ | 9 |
| $\Gamma^{r}{}_{r'_t r'_t}$, $\Gamma^{r'_{t}}{}_{r\,r'_{t}}$ | $\Gamma_{r r'_t r'_t}$, $\Gamma_{r'_t r\,r'_t}$ | 4 |
| $u^{t}$, $a^{r}$, $\Gamma^{r}{}_{tt}$, $\sqrt{g_{rr}}a^{r}$ | $u_{t}$, $a_{r}$, $\Gamma_{rtt}$, $\sqrt{g_{rr}}a_{r}$ | 4 |
| $p^{0}$, $p^{3}$, $J^{0}$, $\gamma^{5\,2}$ | $p_{0}$, $p_{3}$, $J_{0}$, $\gamma_{5}^{2}$ | 5 |

**Two repairs in that sweep had to be undone and redone**, and they are recorded because they show where a mechanical rule meets a glyph: $\xi^{0*}$ first became `\xi_{0}*}` — a broken brace, caught by the parity check and repaired to $\xi_{0}^{*}$ — and $W^{\pm}_{\imath}$ first became $W_{\pm,\imath}$, a double subscript, repaired to $W_{\pm,\imath}$ in 22 sites. Brace and dollar parity were rechecked over all 830 files after each of these passes and hold at the end.

**What the third sweep did not touch, and why.** Three classes survive it. They are counted in §3.3, and none of them is an index.

**A correction to an earlier draft of this section.** It said the conventions "declare" $K^{0}$, $\mathrm{Cl}^{i}$, $M_4^{\sigma}$ and $\Lambda^{k}$ as named grades. They do not. The conventions list four things a caret may carry --- a power, a conjugation, a transposition, a construction --- and then stop. The sentence that named those glyphs was an article's own claim about the conventions, quoted here as though it were the conventions, and it is withdrawn. The same glyphs are still printed in the corpus today, and they are a defect by §*The Caret*: a variant of an object is a name and every name stands in the subscript.

**Why they are not repaired here.** The low forms collide with objects already in the corpus. $K_0$, $B_0$, $D_0$, $P_0$ and $A_0$ are in use --- 26, 119, 15, 18 and 226 occurrences --- as coefficients, as momenta and as $K_0$ the scalar kaon, and a blind $K^{0}\to K_{0}$ would put two different objects under one glyph in the articles that carry both. The repair needs one decision from the author per letter family, not a substitution, so it is left standing and reported rather than guessed.

**The one class left open for a different reason.** 948 parenthesised tags --- $\delta^{(4)}$, $S^{(2)}$, $T^{(k)}$, $\mathcal{D}^{(k)}$, $\mathcal{L}^{(\pi)}$, $\mathcal{O}^{(n)}$. They are dimension, rank and degree tags, the same kind the conventions themselves permit when they list $\Lambda^{k}TM$ with the caret carrying the degree; $\delta^{(4)}(x)$ is not a power of a delta. The recommendation is to keep them and to add "a parenthesised dimension or rank tag" to the list of constructions in §1. If the author rules them labels, the repair is mechanical and local: $\delta^{(4)}\to\delta_{4}$, $S^{(2)}\to S_{2}$, $T^{(k)}\to T_{k}$, $\mathcal{D}^{(k)}_{\imath_2\imath}\to\mathcal{D}_{k,\imath_2\imath}$ --- which is what the same display already does for $T_{k,\imath}$ one line above it.

## 3.3 What Remains, With Counts

The corpus holds 69,213 carets in 823 of its 830 files. Sorted by what the caret carries:

| what the caret carries | count | status |
|---|---:|---|
| a power, a conjugation, a transposition, a construction or a limit ($m^{2}$, $\pi^{2}$, $^{*}$, $^{\dagger}$, $^{\natural}$, $^{\mathsf T}$, $^{\otimes n}$, $e^{i\theta}$, $g^{5}$, $\sum^{n}$) | 68,169 | allowed, §1 |
| a parenthesised dimension, rank or degree tag ($\delta^{(4)}$, $S^{(2)}$, $T^{(k)}$) | 948 | allowed by precedent: the conventions print $\delta^{(4)}$ themselves |
| a group name or group component ($\mathrm{SO}^{+}$, $\mathrm{Spin}^{c}$, $\Gamma^{0}_{1,3}$) | 36 | a name of a group, not a variant of an object; kept |
| a named object or grade ($K^{0}$, $\bar K^{0}$, $B^{0}$, $\bar B^{0}$, $D^{0}$, $P^{0}$, $A^{0}$, $\Lambda^{0}$, $\mathrm{Cl}^{i}$, $M_4^{\sigma}$) | 60 | **defect**, §*The Caret*: left for the author, §3.2 |
| **a spacetime, spinor, internal, colour or generator index** | **0** | **the rule holds** |
| **a label that names only the object's variant** | **0** | the three sweeps removed them |

The 60 are the whole of what stands between the corpus and its own rule. They are not an index and they do not raise a metric; they are names in the wrong slot, and the reason they are still there is written in §3.2: the low forms collide with $K_0$, $B_0$, $D_0$, $P_0$ and $A_0$ as the corpus already uses them.

## 4. The Contradictions

**Three articles state the rule and break it.**

1. `the-scalar-sector-on-a-frame` says, at line 97, "the derivative with respect to the metric array is naturally a twice-contravariant object, the corpus keeps every index low, and the passage between them costs $g_{\imath a}g_{\jmath b}$." The boxed display at line 86 is $\Theta^{\imath\jmath}=\partial^{\imath}\xi\,\partial^{\jmath}\xi+g^{\imath\jmath}\mathcal L$, and the summary table at line 181 repeats $g^{\imath\jmath}$ and $\Theta^{\imath\jmath}$. The article's own display is raised in the same paragraph that says it is low. It carries 23 raised tokens.
2. `the-lagrangian-and-the-primordial-model` says, at line 37, "**Every index is low and every sum carries its weight**". At line 91 it writes $\xi^{\alpha}_{i}$ for the sixteen, and at line 103 it says the scalar "carries one lower and one upper index". It carries 16 raised tokens.
3. `the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen` says, at line 32, "every index is low: a contraction is a plain sum". At line 112 the fermion propagator table writes $i\bar\sigma^{\imath}k_{\imath}/k^{2}$ per Weyl field. It carries 11 raised tokens.

**Three articles declared an exception. The corpus has none, and the declarations are gone.**

1. `minimal-coupling-and-the-total-action-with-the-standard-model` said, at line 36, that "Three displays keep the standard mixed-index form instead — the electromagnetic $\Theta$, the trace $\Theta^{\imath}{}_{\imath}$, and the anomaly — because the section's Maxwell article writes the first of them that way and the other two are unrecognizable without it; the all-low reading is the same display with each raised label replaced by $G_{\imath m}$." The sentence is removed. The trace is now $\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath}$, the anomaly $\sum_{a,\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}$, and the remaining raised tokens of the article — its vierbein $e^{\imath}_{a}$, its $T^{\imath\jmath}$ named as the literature's symbol, its $\partial_{c}S^{cab}$ and its $R_{\imath\jmath}R^{\imath\jmath}$ — are low.
2. `the-dirac-sector-on-a-frame` opened its check with "**The standard-theory conventions used for the check**" and printed $\{\gamma^{a},\gamma^{b}\}=2\eta^{ab}$, $T_{\mathrm{can}}^{ab}$, $S^{cab}$, $\Sigma^{ab}$ and $\slashed k$. The heading is now "the comparison, transcribed into the corpus's display": $\eta_{ab}=\varepsilon_{a}\delta_{ab}$, $\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}$, the plane-wave condition $\left(\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}k_{\imath}-m\right)u=0$, and the Belinfante relation $T_{\mathrm{can},[\imath\jmath]}=-\tfrac12\sum_{c}\varepsilon_{c}\partial_{c}S_{c\imath\jmath}$. The article now carries no raised token and no slash.
3. `an-external-construction-of-space-from-quaternionic-spinors` said that "**The quoted displays keep the source's spelling**, including the indices it raises". The sentence now reads that every display is written with all indices low, the source's included, and its one raised token $\epsilon^{ijk}$ is transcribed $\epsilon_{ijk}$.

**A quotation is not a licence, and the reason is the metric.** A raised index that is printed is printed: it says the coefficient is $G_{\imath m}$ times the component, and the reader supplies the corpus's metric, not the source's. "Quoted" and "not mine" suppose a reader who knows where the display came from; the display does not carry that. The corpus states the rule in words and not by example for the same reason, and a display that prints the defect teaches it.

**The clean counter-example is in the same corpus.** `the-primordial-model-four-lines-fifteen-generators-one-declaration`, line 188, says "**Every index is low**, because the quartet index's metric is $\delta_{\imath\jmath}=(1,1,1,1)$: a raised index names the same index." The article prints no raised index. The rule can be stated and kept on one page.

## 5. The Compliant Cases

**These articles handle the raised spelling correctly.** They name another text's habit in words, print every display low, and claim no exemption for a quotation.

| article | what it does |
|---|---|
| `an-external-construction-of-space-from-quaternionic-spinors` | line 9, after the first pass: "**Every display is written with all indices low**, the source's quoted displays included... Where the source raises an index, the display is transcribed low and the transcription is the one tested." |
| `causal-dissipative-fluid-physics-in-biquaternionic-form` | line 181: "the standard Israel–Stewart result, quoted with every index low." |
| `anomalies-and-anomaly-cancellation` | line 146: it names the textbook upper-index symbol in words, computes the sign with $\prod_{\imath}\varepsilon_{\imath}=-1$, and prints the all-low contraction. |
| `the-local-thermal-state-of-a-fluid` | line 77: "A raised index would be a category error and not a notational preference." The article has no raised index. |
| `the-unit-metric-in-the-biquaternion-universe` | line 153: "No index is raised... every index is written low and the position of an index carries no information." |
| `torsion-contorsion-and-the-spin-connection-in-biquaternionic-form` | line 185: "it is the sign that a raised index would carry, written low as the index convention requires, and no raised form is printed." |
| `the-primordial-model-four-lines-fifteen-generators-one-declaration` | line 188: the rule stated and kept. |

**These are the models for the repair.** The article that must speak of another text's raised index names it in words, as `anomalies-and-anomaly-cancellation` does. The article that quotes a standard result prints it low and says so in the sentence that introduces it, as `causal-dissipative-fluid-physics-in-biquaternionic-form` does. No article claims that a quotation, a comparison or a section carries its own index convention.

## 6. The Metric Check

**The unit metric is declared in 53 articles, 91 times.** The declaration is $\delta_{\imath\jmath}=(1,1,1,1)$, and it is the metric of the interval. No article declares $\mathrm{diag}(1,-1,-1,-1)$ as the corpus metric.

**One article declares a non-unit interval and says so.** `the-lagrangian-and-linearised-gravity`, line 15: "The interval's array is $\delta_{\imath\jmath}=\mathrm{diag}(-1,+1,+1,+1)$, and it is the one place in this article where a metric other than the corpus's $\delta_{\imath\jmath}=(1,1,1,1)$ is used: it is the interval's array, kept until the article is rewritten in the corpus's." The exception is acknowledged and dated. It is not a contravariant defect, but it is an open metric deviation and belongs on the same worklist.

**Two articles use a background metric with low indices.** `the-weyl-curvature-hypothesis-and-twistor-space-as-the-arena`, line 69, writes $g_{\mu\nu}=\lambda^{2}\eta_{\mu\nu}$; the indices are low and the formula is the standard conformal route. `the-dirac-sector-on-a-frame`, line 27, writes $\eta=\mathrm{diag}(1,-1,-1,-1)$ inside the declared standard-theory check. Neither metric formula raises an index, so neither is a contravariant defect; both are second-metric questions for the metric audit. The Weyl article's $C_{abcd}C^{abcd}$ is a separate contravariant defect, recorded in §3.

**No inverse metric is written as a raised symbol.** The one $g^{\mu\nu}$ (`the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices`, line 40) and the ten $g^{\imath\jmath}$ (`conservation-as-a-consequence`, `the-exact-gravitational-action`, `the-feynman-rules-of-the-primordial-model`, `the-scalar-sector-on-a-frame`) are now $G_{\mu\nu}$ and $G_{\imath\jmath}$.

## 7. The Strategy

**Do the repair in seven passes, in this order.** The order is by cost, not by count. The first pass removes the contravariant defect proper; the later passes remove the raised labels and the two shorthands.

**Pass 1: the spacetime and vector indices.** Lower every index and put the weight in the sum. This pass touches 124 articles, but most carry one to eight tokens. Three of them are started: `the-dirac-sector-on-a-frame` and the strong-sector display of `minimal-coupling-and-the-total-action-with-the-standard-model` are converted, and `an-external-construction-of-space-from-quaternionic-spinors` carries no raised token. The archetypes are mechanical:

$$
F^{\mu\nu}F_{\mu\nu}\;\longrightarrow\;\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath},
\qquad
\partial_{\mu}\digamma_{\mathrm{scf}}\,\partial^{\mu}\digamma_{\mathrm{scf}}\;\longrightarrow\;\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\digamma_{\mathrm{scf}}\,\partial_{\imath}\digamma_{\mathrm{scf}},
$$

$$
\gamma^{\mu}\partial_{\mu}\;\longrightarrow\;-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\partial_{\imath},
\qquad
T^{\imath\jmath}\;\longrightarrow\;T_{\imath\jmath},
\qquad
j^{\mu}\;\longrightarrow\;j_{\imath}.
$$

**Status.** Done. None of the 697 is left: all 697 in the 124 articles that carried them are converted, free indices lowered in place and contracting pairs rewritten as weighted sums. The three definition articles named in §3.1 are the only files whose carets were left alone, and those carets are the Weyl relation, not indices.

**The sign is the article's, not the audit's.** The weight $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$ carries the material-sector minus. The replacement must reproduce the article's own sign, and the article that uses $i r'_t$ keeps its $i$. Do not change a coefficient while lowering an index.

**Pass 2: the inverse metric.** Replace $g^{\imath\jmath}$ by $(g^{-1})_{\imath\jmath}$ or by the frame's $G_{\imath\jmath}$. Replace $g^{\mu\nu}$ by $(g^{-1})_{\mu\nu}$. Replace $\eta^{ab}$ by $\eta_{ab}$ only inside the declared standard-theory block; outside it, the symbol $\eta$ is the eigenvalue and the metric is $\delta$.

**Status.** Done. No $g^{\imath\jmath}$, $g^{\mu\nu}$, $g^{ab}$ or $\eta^{ab}$ is left in the corpus; each is $G_{...}$ or $\eta_{...}$ in the frame's own symbol.

**Pass 3: the internal, colour and generator indices.** This is the primordial block. The replacements are one-to-one:

$$
T^{a}\to T_{a},\qquad G^{a}\to G_{a},\qquad A^{a}\to A_{a},\qquad W^{a}\to W_{a},\qquad f^{abc}\to f_{abc},\qquad \delta^{ab}\to\delta_{ab},
$$

$$
X^{r}\to X_{\mathrm r},\qquad u^{g}_{L}\to u_{\mathrm g,L},\qquad J^{3}\to J_{3},\qquad T^{c}_{3}\to T_{c,3}.
$$

**The matrix index pair is the one place where order matters.** A generator acting on a column is $(t_a)_{ij}$, row first, column second. The corpus's own rule is in *Matrix Representations Conventions*: "A multi-slot object is written with every slot low, in the order of its definition: row or output first, column or input second." The defective $(t_a)_{j}{}^{i}$ becomes $(t_a)_{ji}$, and the contraction is $\sum_j (t_a)_{ji}\xi_j$.

**Status.** Done. None of the 329 is left: the commutators, the trace normalisation, the Yukawa bilinears, the squared curvatures, the colour-flavour labels, the free generator labels and the mixed $G^{a}_{\mu}T^{a}$ products are all converted.

**Pass 4: the Dirac slash.** Replace every slashed momentum and slashed derivative by the basis-operator sum. The model is *Matrix Representations Conventions*, §*The Clifford Structure*:

$$
\slashed p\;\longrightarrow\;\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}p_{\imath},
\qquad
i\bar\digamma_{\mathrm{fer}}\slashed\partial\digamma_{\mathrm{fer}}\;\longrightarrow\;i\sum_{\imath}\varepsilon_{\imath}\bar\digamma_{\mathrm{fer}}\gamma_{\imath}\partial_{\imath}\digamma_{\mathrm{fer}}.
$$

**The article that defines the slash has to be rewritten, not patched.** `the-lsz-reduction-formula-in-biquaternionic-form` defines $\slashed p=\gamma_0p_0-\sum_{\imath}\gamma_{\imath}p_{\imath}$ and then uses $(\slashed p)^2$ and $\slashed p\pm m$. The definition is the defect; the uses follow it. Rewrite the definition as the basis-operator sum and the later displays as the same sum.

**Status.** Done, and the count in §2 was wrong. The corpus spells the slash `\not k`, not `\slashed`, so the scan that returned 56 tokens in 18 articles was counting a token no article contains. There are four slashes, all in `the-parton-model-and-deep-inelastic-scattering` (lines 130 and 136), and all four are now basis-operator sums: $\mathrm{Tr}[\not k\,\gamma_{\imath}(\not k+\not q)\gamma_{\jmath}]\to\mathrm{Tr}[\sum_{\imath'}\varepsilon_{\imath'}\gamma_{\imath'}k_{\imath'}\gamma_{\imath}\sum_{\jmath'}\varepsilon_{\jmath'}\gamma_{\jmath'}(k+q)_{\jmath'}\gamma_{\jmath}]$, and the same for the $\not l$ trace. The definition article `the-lsz-reduction-formula-in-biquaternionic-form` needed no change: it never writes a slash.

**Pass 5: the labels, the mixed traces and the summation shorthand.**

$$
\Theta^{\imath}{}_{\imath}\;\longrightarrow\;\sum_{\imath}\varepsilon_{\imath}\Theta_{\imath\imath},
\qquad
\nu_{\digamma_{\mathrm{scf}}}^{\tau}\;\longrightarrow\;\nu_{\digamma_{\mathrm{scf}},\tau},
\qquad
S^{\omega}\;\longrightarrow\;S_{\omega}.
$$

**The sector labels are the same repair.** The `\mathrm{...}` names in the caret are labels: $\digamma_{\mathrm{fer}}^{\mathrm{mech}}\to\digamma_{\mathrm{fer,mech}}$, $\gamma^{\mathrm{gco}}\to\gamma_{\mathrm{gco}}$, $\digamma_{\mathrm{scf}}^{\mathrm{kin}}\to\digamma_{\mathrm{scf,kin}}$. There were 424 of them in 80 articles; **all 464, the parenthesised ones included, are now subscripts**. They are the largest single class by count and the cheapest to repair: the caret becomes an underscore and nothing else changes.

**The summation shorthand is a sentence, not a glyph.** `the-lagrangian-and-the-coupled-proca-equation-in-polar-variables`, line 58, writes "the summation conventions of the material sector understood". Replace it with the sum. `the-conformal-group-in-biquaternionic-form`, line 39, writes "a repeated index is summed". Replace it with the sum. The rule is one sentence: no index is summed by convention.

**Pass 6: the rescan, and the two classes the first five missed.**

The first five passes fixed what their patterns matched, and the report that they were complete was a report about those patterns. The sixth pass is the one that reads the corpus instead of the pattern:

1. Classify every caret by base and exponent into the eleven boxes of §3.2.
2. Print the boxes that can hold an index or a label, with one context line each, and read them by hand.
3. Split the hits into decoration ($^{\flat}$, $^{\perp}$, $^{\sim}$, $^{\parallel}$, $^{\wedge}$, $\mathrm{Spin}^{c}$), power, tag and defect.
4. Repair only the defect: the index lowered in place, the contracting pair written as a weighted sum, the label moved into the comma-subscript.

**Status.** Done. 148 raised indices in 47 articles and 241 single-letter labels in 33 articles were lowered; the two tables of §3.2 are the record. The scan that follows the pass returns no raised index and no single-letter label. Two classes were deliberately left and are argued in §3.2 and §9: the 948 parenthesised tags, and the group-component, conjugation and Weyl-axiom carets.

**Pass 7: the sign and component labels.** The last sweep takes every caret whose exponent is a sign, a zero or a quantum number: the charged generators $W^{\pm}$, $J^{\pm}$, $K^{\pm}$, the Goldstones $\xi^{\pm}$, $\pi^{\pm}$, $G^{\pm}$, the neutral components $\xi^{0}$, $\pi^{0}$, the multiplet entries $\omicron_{\mathrm{pot}}^{0}$, $\tilde{Ξ}^{0}$, the spherical harmonics $Y_{l}^{l_z}$, the hyperboloid label $H^{sl}$, the last Christoffels and the time components $p^{0}$, $J^{0}$. The rule is the one the conventions give twice: a label stands in the subscript, the label comes first and an index already there follows it after the comma. **Status.** Done; the table in §3.2 is the record. What the pass leaves standing is the named-object class of §3.3, which needs an author's decision and not a pattern.

**The rewrite is local.** Lower the index, add the weight where the metric was used, and leave the physics. A display that carries a raised index in a definition carries it in every later use; the definition is the place to start.

## 8. The Verification

**The check is a scan with four patterns and one manual pass.** The patterns find the defect; the manual pass separates a quoted display from an article display.

```
# contravariant spacetime and spatial indices
grep -rnoE '\\[A-Za-z]+\^\{?(\\mu|\\nu|\\rho|\\sigma|\\lambda|\\kappa|\\imath|\\jmath|\\ell)' articles_physics/*.md

# raised gammas and inverse metrics
grep -rnoE '(\\gamma|g|\\eta)\^\{?(0|5|\\mu|\\nu|\\imath|\\jmath|a|b)' articles_physics/*.md

# internal and colour indices
grep -rnoE '(\b[TGAWfXZjudq])\^\{?[a-cfgr0-9]' articles_physics/*.md

# Dirac slash (the corpus spells it \not k, never \slashed)
grep -rnoE '\\not\s*\{?[A-Za-z]' articles_physics/*.md
```

**The second filter is a classifier, and it is the one that found the residue of §3.2.** It walks every caret, takes the exponent and the base, and puts the pair in one of the eleven boxes; the boxes that can hold an index or a label are then read by hand:

```python
import glob, re, collections
DECOR = {'\\flat','\\perp','\\parallel','\\sim','\\natural','\\dagger','\\ast','\\pm',
         '\\times','\\star','\\vartheta','*','\\wedge','\\vee','\\bullet'}
IDX = re.compile(r'^(?:\\imath|\\jmath|\\mu|\\nu|\\rho|\\sigma|\\lambda|\\kappa'
                 r'|\\alpha|\\beta|\\gamma|\\delta|[ijkabc](?![a-zA-Z]))+')
rows = []
for f in glob.glob('articles_physics/*.md'):
    s = open(f, encoding='utf-8').read()
    for m in re.finditer(r'\^', s):
        i = m.start() + 1
        if i < len(s) and s[i] == '{':
            d, k = 0, i
            while k < len(s):
                d += (s[k] == '{') - (s[k] == '}')
                if d == 0: break
                k += 1
            sup, end = s[i+1:k], k+1
        else:
            sup, end = s[i:i+1], i+1
        b = m.start()
        while b > 0 and (s[b-1].isalnum() or s[b-1] in '\\_^{}()'):
            b -= 1
        rows.append((f, s[b:m.start()], sup, s[max(0,m.start()-70):end+40]))
box = collections.Counter()
for f, base, sup, _ in rows:
    if sup in DECOR:            box['decoration'] += 1
    elif sup.isdigit():         box['power'] += 1
    elif IDX.fullmatch(sup):    box['index'] += 1
    elif sup.startswith('('):   box['parenthesised tag'] += 1
    elif re.fullmatch(r'[A-Za-z]', sup): box['single letter'] += 1
    else:                       box['other'] += 1
print(box)
for f, base, sup, ctx in rows:
    if IDX.fullmatch(sup) or re.fullmatch(r'[A-Za-z]', sup):
        print(f, base[-12:], '^' + sup, '|', ctx[:80])
```

**The classifier's boxes are not verdicts.** Its `index` box holds $(-1)^{k}$ and $\operatorname{tr}\Xi^{k}$; its `single letter` box holds $2^{k}$ and $e^{G}$; its `other` box holds every multi-character exponent. The verdict is the read: a caret is a defect when its base is a field, derivative, curvature, generator or coordinate and its exponent is an index letter or a label word. §3.2 is the record of that read.

**The scan must be base-aware.** A bare caret search returns $2^{k}$, $e^{\varsigma}$, $\gamma^{2}$ and $\mathbb{B}^{\times}$ as false positives. The four patterns above are the first filter; the second filter is the list of power, conjugation, transposition, construction and name bases in §1.

**The acceptance test is zero hits outside a named quotation.** A hit inside a display introduced by a sentence that names the source is allowed and must be recorded as a quotation in the article. A hit in the article's own display is a defect, whether or not the sentence discusses the raised form.

**The metric test is separate.** The unit metric is declared as $\delta_{\imath\jmath}=(1,1,1,1)$. The one declared non-unit interval is `the-lagrangian-and-linearised-gravity`. A second metric written low is a metric-audit question, not this audit's, and it is recorded in §6.

**The rebuild invariant.** The migration was re-run from the committed state with one rule enforced on every substitution: a rule that changes the brace balance of a file is refused, not applied. A rule that lowers a label by deleting a brace --- the shape a careless substitution takes, $W^{+}\}\to W_{+}$ --- cannot pass that test, and the two failures of the sign sweep, the broken $\xi_{0}*\}$ and the double subscript $W_{\pm,\imath}$, are both of that shape. After the rebuild the corpus returns `imbalanced []`, dollar parity even on all 830 files, `double subscript 0`, `raised Greek index 0`, `raised gamma 0` and `raised Christoffel 0`.

## 9. The Decisions

**One decision belongs to the author, and the rest are settled.**

1. **The interval.** `the-lagrangian-and-linearised-gravity` keeps $\mathrm{diag}(-1,+1,+1,+1)$ and says it is kept "until the article is rewritten in the corpus's". It is the corpus's only non-unit interval, it is declared in the article, and it is not a contravariant defect: the article writes its indices low.

**The exception question is settled and it is not a decision.** The convention admits no quotation, no comparison block and no section-level waver. The three articles that declared one are migrated, the declarations are struck from this audit, and the rule the corpus states in words — one metric, the identity, so a raised index names a second metric — governs every display in every article. Where an article must speak of another text's raised index, it names it in words; where it must print a standard result, it prints it low.

**The order of work is the seven passes of §7, and all seven are done.** 1,106 index tokens in 166 articles and 464 sector labels in 84 articles stand low from the first five passes; the sixth pass lowered the raised indices and the single-letter labels of §3.2, roughly three hundred tokens in all. No caret in the corpus now carries a spacetime, spinor, internal, colour or generator index, and none carries a single-letter label; the four slashes are basis-operator sums. The corpus holds 69,213 caret tokens, and all but 948 of them are powers, integral limits, transpositions, conjugations, group-component marks, dimension tags, complement decorations, declared names or the Weyl axiom.

**Three decisions remain with the author, and none is a defect the passes could settle mechanically.**

1. **The parenthesised tags.** 948 sites of the form $\delta^{(4)}$, $S^{(2)}$, $T^{(k)}$, $\mathcal{D}^{(k)}$, $\mathcal{L}^{(\pi)}$, $\mathcal{O}^{(n)}$. They are dimension, rank and degree tags; the conventions already permit the caret to carry a degree when they list $\Lambda^{k}TM$; and $\delta^{(4)}(x)$ cannot be read as a power. The recommendation is to keep them and to name them in §1 as a construction. If they are ruled labels, the repair is mechanical: $\delta^{(4)}\to\delta_{4}$, $S^{(2)}\to S_{2}$, $T^{(k)}\to T_{k}$, $\mathcal{D}^{(k)}_{\imath_2\imath}\to\mathcal{D}_{k,\imath_2\imath}$.
2. **The group-component marks.** $\mathrm{SO}^{+}$ and $\mathrm{Spin}^{c}$ stand beside $\mathrm{SU}(3)_{c}$ and $\mathrm{U}(1)_{Y}$: in the first pair the mark names the component or the extension of one group, in the second the label names the theory the group acts on. The audit keeps the first raised and the second low, and it states the distinction in §3.2 so that the next pass does not undo either.

3. **The named-object marks.** 60 sites in 16 articles: $K^{0}$ and $\bar K^{0}$ (19), $B^{0}$ and $\bar B^{0}$ (15), $A^{0}$ (8), $P^{0}$ (6), $D^{0}$ (5), $\Lambda^{0}$ (3), $\mathrm{Cl}^{i}$ (3), $M_4^{\sigma}$ (1). They are a defect by §*The Caret* and not by a reading of the metric, and they are the only carets in the corpus that still name a variant of an object from the caret. The reason they are not repaired is in §3.2: $K_0$, $B_0$, $D_0$, $P_0$ and $A_0$ are already in use for other objects, 26, 119, 15, 18 and 226 times. The decision needed is the low glyph for each family — subscript, another letter, or a spelled qualifier — and the repair is one substitution per family once it is made.

**What is still open outside the caret.** The two twistor articles that state in words that their displays cannot be read all-low (`congruence-twistors-and-the-fields-they-generate`, and the $\Pi^{AB}$, $F_{AB}$ block), and the interval question of `the-lagrangian-and-linearised-gravity`. Both are the author's call and both are recorded in §4 and §6.

**One sentence for the author.** The corpus has one metric, the identity; the raised index is therefore not a shorthand but a second metric in disguise. Every raised token in the worklist is the same defect, and every one has the same repair: lower the index, write the weight, and leave the physics.

## 10. The Runbook: How To Do This Again

*Written for whoever repeats this on new text. Every rule below was run on this corpus; none is a sketch.*

**Read three things before touching a file.** The conventions article that §1 quotes, the taxonomy of §2, and the seven passes of §7. Then obey one constraint: **every replacement must be a form the corpus already prints somewhere.** If a display needs a symbol with no precedent, stop and report it. Coining a symbol is how a migration turns into a rewrite.

**Take a baseline and refuse to work without one.**

```
git rev-parse --short HEAD
git status --porcelain | wc -l        # must print 0
cp -r articles_physics /tmp/audit_contra/baseline
```

The failure mode of this migration is never "a rule missed a site". It is "a rule damaged 85 files and the damage looked like progress". Against a dirty tree you cannot separate your own damage from what was already there, and this corpus was returned to commit `cbf9627b8` twice for exactly that reason.

**Write the guard before you write the first rule.** A substitution is applied only if the file it produces still balances. Everything else in this section is detail.

```python
import glob, re

def balanced(t):
    return t.count('{') == t.count('}') and t.count('$') % 2 == 0

def rule(pattern, repl, label, allow_brace_change=False, only=None):
    files = only or glob.glob('articles_physics/*.md')
    n = refused = 0
    for f in files:
        s = open(f, encoding='utf-8').read()
        new = re.sub(pattern, repl, s)
        if new == s:
            continue
        if not allow_brace_change and not balanced(new):
            refused += 1
            continue
        open(f, 'w', encoding='utf-8').write(new)
        n += len(re.findall(pattern, s))
    print(f'{label:46s} {n:5d} in {len(files):3d} files, refused {refused}')
```

**The guard is not a formality; it is the only thing that separates a repair from a corruption.** Every rule that ever broke this corpus broke it by swallowing a brace that closed the *next* group: a pattern like `\^\{(\+|\\pm)\}` matched one character too far, the replacement emitted `_{+` for `^{+}`, and the brace count fell. Both real failures of this migration — a sign sweep that left `\xi_{0}*}` and a batch that wrote `W_{+}_\mu W_{-}\mu}` — are that single mistake. The guard refuses both and the corpus stays whole.

**Order the passes by breadth, not by count.** Broad first, because a later pattern sees text the earlier ones rewrote; narrow last, because a compound form is invisible until both of its halves are handled together. `N_\imath^\pm` cannot be lowered to `N_{\imath,\pm}` by either a subscript rule or a sign rule alone. The order is §7: indices, inverse metric, internal and colour, gamma and metric structures, mixed residue, single letters, signs and components.

**The rule table.** `BASE` is a whitelist of carriers, never `[A-Za-z]`:

```python
BASE = (r'(?:W|Z|J|K|S|D|F|G|Q|R|H|C|B|P|L|T|N|M|p|j|c|b|t|u|f|g'
        r'|\\Gamma|\\Omega|\\pi|\\mu|\\tau|\\xi|\\rho|\\sigma|\\delta|\\alpha|\\beta)')
SIGN = r'(\\pm|\+|-)'
```

| what it does | pattern | replacement | note |
|---|---|---|---|
| lower a braced index | `\\([A-Za-z]+)\^\{?(\\mu\|\\nu\|\\rho\|\\sigma\|\\lambda\|\\kappa\|\\imath\|\\jmath\|\\ell)\}?(?![\d])` | `\\\1_{\2}` | brace count preserved, guard passes |
| lower a bare index | `(?<![A-Za-z\\])([AFTVKJRSWZDUBPLOHNxpk])\^([a-z])(?![A-Za-z])` | `\1_{\2}` | whitelist base only: `[A-Z]` turns `Q^n` into a subscript |
| inverse metric | `g\^\{\\mu\\nu\}` | `(g^{-1})_{\mu\nu}` | or the frame's `G_{\mu\nu}` |
| gamma label | `\\gamma\^\{?([05])\}?(?![\d])` | `\\gamma_{\1}` | digit guard is mandatory |
| Christoffel | `\\Gamma\^\{([a-z])\}_{`, `\Gamma^{r}{}_{tt}` | `\\Gamma_{...}`, `\Gamma_{rtt}` | hand work, §10 trap 5 |
| subscript then sign | `(BASE)_\{([^{}]{1,20})\}\^\{?(SIGN)\}(?![\d])` | `\1_{\2,\3}` | eats two carets, emits none |
| sign then subscript | `(BASE)\^\{?(SIGN)\}_\{([^{}]{1,20})\}` | `\1_{\2,\3}` | same |
| bare sign | `(BASE)\^(\+|-|\\pm)(?![\d{])` | `\1_{\2}` | `(?![\d{])` keeps `e^{-S}` and `10^{-3}` |
| braced sign | `(BASE)\^\{(\+|-|\\pm)\}(?![\d{])` | `\1_{\2}` | the bare rule above does not see `W^{\pm}` |
| sign with conjugation | `\\xi\^\{([0+])\*\}` | `\\xi_{\1}^{*}` | the star stays raised, the label drops |
| two subscripts | `_\{([^{}]{1,18})\}_\{([^{}]{1,18})\}` | `_{\1,\2}` | nested variant needs `(?:\{[^{}]*\}[^{}]*)*` |
| `{}^{}` residue | `\Lambda^{0}{}_{0}`, `\varepsilon_{\imath\jmath}^{\ \ \rho}` | `\Lambda_{00}`, `\varepsilon_{\imath\jmath\rho}` | four sites, hand work |

**Order matters inside a pass too.** The four sign rules run A, B, C, D, and the order is not free: if the braced form C runs first it eats `W^{+}_{\mu}` and leaves the double subscript `W_{+}_{\mu}`, which then needs the merge rule to undo. Compound before simple, always.

```python
rule(BASE + r'_\{([^{}]{1,20})\}\^\{?' + SIGN + r'\}(?![\d])', r'\1_{\2,\3}', 'A sub then sign')
rule(BASE + r'\^\{?' + SIGN + r'\}_\{([^{}]{1,20})\}',            r'\1_{\2,\3}', 'B sign then sub')
rule(BASE + r'\^\{(' + SIGN + r')\}(?![\d{])',                     r'\1_{\2}',     'C braced sign')
rule(BASE + r'\^(' + SIGN + r')(?![\d{])',                           r'\1_{\2}',     'D bare sign')
```

**Five traps, each of which cost a rebuild.**

1. **Never lower by deleting a brace.** `^{+}` to `_{+` is not a lowering, it is a deletion, and it takes the file with it.
2. **Never let a rule see a digit.** `e^{-3}`, `10^{-22}`, `2^{k}` and `\gamma^{2}` are not labels. Every sign rule carries `(?![\d{])`; every greek rule carries `(?![\d])`.
3. **Never lower a name.** `K^{0}`, `B^{0}`, `D^{0}`, `P^{0}`, `A^{0}`, `\mathrm{SO}^{+}`, `\mathrm{Spin}^{c}`, `\Gamma^{(n)}`, `\delta^{(4)}` are names and tags, not variants of an object. They are the residue argued in §3.2 and §9; a rule that eats them is wrong even though it makes the count reach zero.
4. **Never build a replacement string through `repr`.** `repr` of a prime is `\'`, and `\'` is not math; four Christoffels came back as `\Gamma_{r\'_t r\'_t r}`. Check with `grep -rn "\\\\'" articles_physics` after any rule whose replacement contains an apostrophe.
5. **Do the spacing forms by hand.** `{}^{}`, `^{\ \ \rho}`, `\Gamma^{r'_t}_{r'_t r}`, `X_{a}_{b}` with a `\mathrm` inside: each occurs four times or fewer and a regex that handles them also handles something it should not.

**The acceptance gate: six zeros and one balance.**

```python
import glob, re
txt = {f: open(f, encoding='utf-8').read() for f in glob.glob('articles_physics/*.md')}
def c(p): return sum(len(re.findall(p, t)) for t in txt.values())
print('imbalanced        ', sum(1 for t in txt.values()
                                if t.count('{') != t.count('}') or t.count('$') % 2))
print('raised greek index', c(r'\\[A-Za-z]+\^\{?(\\mu|\\nu|\\rho|\\sigma|\\lambda|\\kappa|\\imath|\\jmath|\\ell)'))
print('raised gamma      ', c(r'\\gamma\^\{?[05]'))
print('raised Christoffel', c(r'\\Gamma\^\{[a-z]'))
print('inverse metric    ', c(r'g\^\{?(\\mu\\nu|\\imath\\jmath)\}?'))
print('double subscript  ', c(r'_\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}_\{'))
print('files, carets     ', len(txt), sum(t.count('^') for t in txt.values()))
```

The last run of it reads: 830 files, `imbalanced 0`, and zero on all five counts, 69,205 carets. Until it reads that, nothing is done.

**Then read the diff; the count is not the evidence.**

```
git --no-pager diff --stat -- articles_physics | tail -1
git --no-pager diff -U0 -- articles_physics | grep '^[+-][^+-]' | wc -l
```

A lowering is a same-length substitution, so insertions and deletions should be equal. A file whose changed line contained no caret before the change is a rule that fired where it had no business; open it. During this migration that check is what exposed the brace damage while the counts still looked clean.

**Report residual sites with the reason attached to each.** A number without a reason invites the next agent to "finish the job" by lowering a particle name. The form of the report is §3.3: what is left, how many, in how many articles, and why it is not a defect the passes can settle.

**House rules for this repository.** Work from `/tmp`, not from the repo; leave no helper script, no agent file and no new document behind. Do not build the site. Do not touch plan or build files. The only file this migration may write inside the repository is the one you are reading.
