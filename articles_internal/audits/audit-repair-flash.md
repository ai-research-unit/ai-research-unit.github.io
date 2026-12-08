# __Audit and Repair: Biquaternion Universe Electrodynamics__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **Internal note, not an article.** It is the review record and the repair ledger of the
category *Biquaternion Universe Electrodynamics* in `physics.md` (seventeen slot subsections; forty-three articles as
found, fifty-seven as left). The
article count of the audit folder is not part of the physics count; see `audit-appendix.md` for the rule.

*Scope.* The 43 menu-linked articles the category held at the start, the 57 it holds now, their simplified twins, and
the two menus (`physics.md`, `physics_simplified.md`). Every claim below is either a measured count, a verified arithmetic error, or a convention
violation cited to the convention article that states the rule.

*Verdict.* **The section skeleton was copied; the article architecture was not.** The sixteen headings of the
category reproduce *Biquaternion Universe Particle Generic Model*, *... Primordial Model* and *... Standard Model*
exactly. Twelve of the sixteen headings are carried by a single 497–855-word note with no cross-links, no simplified
twin, no `Summary of Notation` and no `Further Reading`. Those twelve are the whole model backbone: fields, density,
promotion, chain, diagram, regulator, one-loop, coefficient, effective theory, gauge identity, fluid, thermodynamics.
The category therefore *reads* as a peer of the three model categories and *is* a stub in exactly the places where
the architecture lives.

---

## Part 1. The measurement

### 1.1 The corpus benchmark

| measure | corpus (1,004 physics articles) | Electrodynamics |
|---|---:|---:|
| articles | 1,004 | 43 |
| words, median | 3,882 | 602 (the twelve) |
| articles under 1,000 words | 36 | 12 |
| have a simplified twin | 992 (98.8 %) | 31/43 |
| have `Summary of Notation` | 958 (95.4 %) | 31/43 |
| have `Further Reading` | 972 (96.8 %) | 31/43 |
| internal cross-links (the twelve) | standard 6–15 | **0** |

The nine shortest articles of the entire physics corpus are all in this category. All twelve are under 900 words.

### 1.2 The sibling category, slot for slot

*Biquaternion Universe Force-Free* is the other category built on the same sixteen-slot ladder, and it is the honest
comparison because it is also a particular case of the model rather than a model.

| measure | Force-Free slot articles | Electrodynamics slot articles |
|---|---:|---:|
| count | 15 | 12 |
| mean words | 1,656 | 602 |
| mean internal links | 5.5 | 0.0 |
| simplified twins | 15/15 | 0/12 |

### 1.3 The structural smoking gun

`physics.md` calls the category **Electrodynamics**, gives it sixteen sections and 43 articles. `physics_simplified.md`
still calls it **Electromagnetism**, keeps the four old thematic sections, and lists **31 articles**. The twelve
missing simplified entries are exactly the twelve stubs. The migration was performed on one side only, which is why
the defect is invisible from the full menu and total from the simplified one.

---

## Part 2. The defects found in the twelve

| # | where | the defect | the fix |
|---|---|---|---|
| D1 | Chain, Promotion | $\hbar$ appears in the exponent, $Z=\int e^{\frac{i}{\hbar}(S+\cdots)}$ and $1/(i\hbar)$ | the corpus admits no $\hbar$; the quantum is $h/2\pi$ and $Z=\exp(\frac{2\pi i}{h}W)$ |
| D2 | Chain, Diagram, One-Loop | raised indices and $g_{\mu\nu}$: $\Pi^{\mu\nu}$, $k^{\mu}$, $g^{\mu\nu}$ | the metric is the unit $\delta_{\mu\nu}$ and every corpus index is low |
| D3 | Density, Diagram | the derivative carries $q$, the vertex carries $e$, and the two are never related | one symbol $\varrho$ throughout, with $\varrho=-e$ for the electron; $\varrho^{2}/(4\pi)=\alpha$ |
| D4 | Fields | "$F\tilde F$ … absent by the abelian structure" in the summary, after the list correctly calls it a total derivative | a total derivative is *not* absent, it is unobservable; its coefficient is the omitted $\theta$ |
| D5 | One-Loop, Coefficient | $\Delta E=\frac{4\alpha^{5}m_ec^{2}}{3\pi}\ln\frac{1}{\alpha}$ evaluates to $5.34$ GHz against a measured $1.0578$ GHz | the Bethe estimate is $\frac{\alpha^{5}m_ec^{2}}{3\pi}\ln\frac{1}{\pi\alpha}\approx1.02$ GHz |
| D6 | Coefficient | $\alpha(\mu)=\alpha_0/(1-\frac{\alpha_0}{3\pi}\ln(\mu/\mu_0))$ is too small by two | with $\ln(\mu/\mu_0)$ the coefficient is $\frac{2\alpha_0}{3\pi}$; $\frac{\alpha_0}{3\pi}$ belongs to $\ln(\mu^{2}/\mu_0^{2})$ |
| D7 | Gauge | "the trace anomaly … the third of the three anomalies", after the Ward identity and BRST were the first two | the Ward identity is an identity and BRST a cohomology; the anomalies are the axial and the trace, and they are two |
| D8 | Regulator | the $\beta$ function is stated without its residue and without saying which coefficient is scheme-independent | $\beta$ is the residue of $Z_3$; $b_0$ is scheme-independent and $b_1$ is not |
| D9 | Chain | the article summarises eight rungs and links to none of the generic chain articles it compresses | eight links, one per rung, plus the two hub articles |
| D10 | Promotion | the mode expansion uses $\vec\nu_\Phi$ and $\vec\nu_2$ for one variable | one symbol, $\vec k$ |
| D11 | Fluid, Thermodynamics | the two articles state a union but never state the single-carrier limit | the single-carrier limit is stated: one flow, one temperature, one equation of state |
| D12 | all twelve | no `Checks`, no `Summary of Notation`, no `Further Reading`, no boxed answer, no `What it does not do` | the house grammar, applied |

---

## Part 3. The mirror plan

The repair chooses neither pure Option A (one article per slot) nor the full Standard-Model mirror (which would
import colour, ghosts and the weak sector that the abelian projection deletes). It takes **the mirror as far as the
single abelian carrier allows**: every slot of the three model categories that has a physical content in an abelian
gauge theory gets its own article, and every article whose subject is non-abelian is replaced by its abelian shadow or
omitted with the reason stated in the audit.

| slot | before | after | the new articles |
|---|---|---|---|
| Origin | 1 | 1 | — |
| Fields | 1 thin + 3 | 6 | the census rule; the completeness of the abelian list |
| Density and Action | 1 thin + 1 | 5 | the complete action; the Noether current and the traceless stress tensor; the Hamiltonian and Gauss's law as a first-class constraint |
| Field Equation | 3 | 3 | — |
| Force | 3 | 3 | — |
| Promotion | 1 thin + 1 | 3 | the Fock space and the two transverse polarisations |
| Chain | 1 thin | 3 | the generating functional; the two propagators |
| Diagram | 1 thin | 3 | the tree amplitudes; crossing |
| Regulator | 1 thin | 2 | the vector Ward identity |
| One-Loop | 1 thin | 2 | the running of the charge |
| What the Coefficient Is For | 1 thin | 1 | — |
| Effective Theory | 1 thin + 5 | 6 | — |
| Gauge, Anomaly, Axioms | 1 thin + 1 | 3 | the current algebra |
| Fluid | 1 thin | 1 | — |
| Thermodynamics | 1 thin | 2 | the photon gas and the pair plasma |
| Particular Cases | 7 | 7 | — |
| Deformations | 6 | 6 | — |

**Result: 43 → 57 articles.** Twelve rewritten, fourteen added, each with a simplified twin, each twin a pair
with its full article, and the slot counts above summing to the fifty-seven entries of the menu. The category then has
the same *shape* as the three model categories: a thin Origin, a Fields block with a census and a completeness proof,
a Density block with the action and the constraints, a chain with a generating functional and named propagators, a
diagram block with the rules and the amplitudes, a regulator, a one-loop block with the named diagram, a coefficient
block with the running, the effective theory with the matching, the gauge block with the anomaly, a fluid block with
the current algebra, and a thermodynamics block with the two gases.

**What the mirror deliberately does not import.** The gluon and ghost loops (no colour), the ghost field (an abelian
gauge fixing needs none), the $5C_A/3$ and the $11C_A/3$ (no adjoint), the NSVZ all-order result (no $\mathcal N=1$
supersymmetry), the anomaly cancellation between species (the vector current is anomaly-free by itself), the CKM and
PMNS matrices (no flavour-changing photon coupling), the $\rho$ parameter and the oblique parameters (no
$\mathrm{SU}(2)$), the Coleman–Weinberg mechanism at tree level (no scalar sector beyond the optional singlet), and
the theta vacuum (the $\theta$ term is a total derivative and the abelian group has one component). Each omission is a
theorem about the projection, not a gap in the repair, and each is recorded in the article that would have carried it.

---

## Part 4. What the repair executed

| item | files |
|---|---|
| the twelve rewrites | `the-fields-and-admissible-terms-of-electrodynamics`, `the-density-and-the-action-of-electrodynamics`, `the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space`, `the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section`, `the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes`, `the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function`, `the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running`, `what-the-one-loop-coefficient-is-for-in-electrodynamics`, `the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background`, `the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics`, `the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule`, `the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace` |
| the fourteen additions | `the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list`, `the-completeness-of-the-abelian-list-why-no-other-dimension-four-piece-exists`, `the-complete-action-of-electrodynamics-the-integral-of-the-density`, `the-noether-current-and-the-traceless-stress-tensor-of-electrodynamics`, `the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint`, `the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations`, `the-generating-functional-of-electrodynamics-the-source-the-vacuum-subtraction-and-the-taylor-expansion`, `the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse`, `the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation`, `crossing-in-electrodynamics-one-amplitude-four-processes`, `the-vector-ward-identity-and-why-the-charge-is-not-renormalised`, `the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling`, `the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart`, `the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature` |
| the twins | one `_simplified` file per article above, each linking back to its full article |
| the menus | `physics.md`: the fourteen additions placed in their slots, 57 entries in seventeen slots; `physics_simplified.md`: the *Electromagnetism* block rebuilt on the same seventeen slots and the same 57 slugs, replacing the four thematic groupings it carried |

Three planned articles were not written, and the table above records where their content sits. The vacuum
polarisation is carried by *The One-Loop Coefficient* and by *The Vector Ward Identity*; the axial anomaly by *The
Gauge Identity, the Anomaly, and the Axioms* and by *The Current Algebra*; the de-gauging by *Electromagnetism as a
Particular Case of the SMEFT Lagrangian*, which states the boundary $e=g g_{\mathrm Y}/\sqrt{g^{2}+g_{\mathrm Y}^{2}}$.
The effective theory kept its existing five articles and gained none: the Euler–Heisenberg article already carries
the matching.

---

## Part 5. The rules the repair obeyed

1. **No new physics.** Every number printed in the repaired articles is either the corpus's own or a standard
   textbook value recomputed here and marked as such. Where a value depends on the corpus's normalisation, the
   article says so in the line that prints it.
2. **No $\hbar$.** The quantum is $h/2\pi$, and $h$ enters as the single factor of the angle $\theta=2\pi S/h$.
3. **No raised index and no $g_{\mu\nu}$.** The metric is $\delta_{\mu\nu}$ and every index is low.
4. **One charge symbol.** $\varrho$ is the charge, $\varrho=-e$ for the electron, and $\varrho^{2}/(4\pi)=\alpha$.
5. **The house grammar.** Title, simplified link, comment, Introduction with *What this article is* and *The claim*,
   one boxed answer, thematic sections, `Checks`, `Summary`, `Summary of Notation`, `Further Reading`.
6. **The refusals are stated.** Every article says what the abelian projection forbids it to compute, in the place
   where the reader would otherwise expect the computation.


---

## Part 6. Verification of the executed state

### 6.1 Measured

| check | result |
|---|---|
| menu entries in the category (`physics.md`) | 57, in seventeen slots |
| menu entries in the simplified menu (`physics_simplified.md`) | 57, in the same seventeen slots, the same slugs |
| full articles without a simplified twin | 0 |
| simplified twins whose header does not link back to the full article | 0 |
| internal links in the twenty-six repaired articles that do not resolve to a source file | 0 (eleven did, and were corrected) |
| comment blocks opened and closed in either menu block | balanced (18/18 and 1/1) |

The eleven links were: the Ward identity cited under a slug without its `and`; the expectation-value article cited by
its old title; a *Waves in a Medium* article that does not exist, replaced by *Exercise: Plane-Wave Propagation in a
Medium*; the free-layer gauge article cited by a title it does not carry; an *Abelian Ward Identity* article that does
not exist, replaced by *The Ward–Takahashi Identities*; and four links in *The Current Algebra* — the current-algebra
hub, the Gordon decomposition, Goldstone's theorem, and the QED piece in place of a charge-table article that does not
exist. Each replacement resolves to a source present in `articles_physics/`.

### 6.2 Remaining, outside this category

1. **Fifty-six simplified twins elsewhere carry no menu entry.** They are the Dirac, Klein–Gordon and Proca families of
   *Relativistic Quantum Theory*, reachable from their full articles and not indexed in `physics_simplified.md`. This
   is a defect of that category's menu, not of this one, and is recorded here because it was found while counting.
2. **The category is named *Electromagnetism* in the simplified menu and *Electrodynamics* in the full menu.** The
   section text was left under its existing heading; renaming it changes the index page and was not done.
3. **`Z_3` in one link label** prints as plain text rather than a subscript. Cosmetic, one line.
4. **This audit's own Part 3 and Part 4 named four articles that were never written** — the vacuum polarisation, the
   axial anomaly, the Euler–Heisenberg matching and the de-gauging. They are corrected above to the files that exist.
   The lesson is in the record: a plan table is not a file listing, and the listing was checked file by file.
