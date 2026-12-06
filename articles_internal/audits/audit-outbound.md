# __Audit Outbound: Forward References and the Reading Order__

*Status.* Analysis 2026-11-27 on baseline `6ee5793e6`, and the migration has begun: §12 logs the order of operations and the edits applied so far (Packages 2 and 4, verified; Package 3 withdrawn after checking the RQT spin matrices). Sections 2–9 remain the baseline snapshot. The raw edge list is `articles_internal/audits/audit-outbound-edges.tsv` (781 rows, one per body-layer forward link at baseline). The scope is every local link in `articles_physics/*.md`; the order of `physics.md` is taken as the reading order. Links to `articles_maths/` are counted but excluded from the forward test, because the maths corpus has its own order.

*The one-line answer.* The corpus is not a backward-only sequence. Forty-four percent of its internal physics links point forward, and its prose links are split almost exactly fifty-fifty. Most of that is deliberate: Further Reading accounts for 64% of the forward links, and a handful of hub articles account for most of the rest. The audit does not find a physical contradiction. It finds five load-bearing deferrals and one systematic top-down order: the synthesis is placed before the detail it cites. That is the thing to fix if the corpus is meant to be read front to back.

## 1. The Answer in One Page

1. **Do not try to remove every forward link.** The body-link graph has a 151-article strongly connected component. No reordering alone can remove the forward links inside it; you would have to cut links or accept the web. The corpus is a reference web with a menu order, not a proof sequence.
2. **If you want a linear order, adopt one rule: no body link that skips a category.** There are 260 such links, from 79 articles, and they are the ones that make a reader jump over whole sections. Adjacent-category links and same-category links to the next few articles can stay.
3. **Move the five foundations first.** The compact-sector ceiling (281), the entropy functional (706), the weak sector and electroweak breaking (318, 338), and the quantum-fluid instances (450, 523, 524) are clearly used before they are defined. The general fluid machinery (688–694) is the fifth case, but it needs a check of 190 first: it may be a legitimate limit pointer rather than a deferral. Moving the clear cases removes more forward links than any editing campaign, and it makes the claims verifiable where they are made.
4. **Convert optional pointers to plain text, not delete the sentence.** Many forward links are "the case is worked in X" or "the full argument is in Y". Keep the title, drop the hyperlink. The prose still reads; the jump disappears.
5. **Keep Further Reading and the indexes.** Further Reading is a bibliography, not a reading-order dependency. The Quantisation Hub (155), Sector Hub (271), and category introductions (182, 191) are navigational indexes; their forward links are their job. The audit treats them as exempt and says so.

## 2. The Counts

The corpus has 755 physics articles in 14 categories. The parse found 5,758 outbound links in those articles.

| target kind | links |
|---|---:|
| physics article in the same corpus | 4,961 |
| maths article | 778 |
| internal other | 18 |
| other relative | 1 |
| **total** | **5,758** |

Of the 4,961 physics-internal links, 2,772 point backward, 2,186 point forward, and 3 are self-links. The forward share is 44.1%.

The forward links are not evenly distributed across article sections.

| section | forward | backward | self | forward share |
|---|---:|---:|---:|---:|
| Further Reading | 1,405 | 2,003 | 3 | 41.2% |
| Body prose | 763 | 756 | 0 | 50.2% |
| Summary | 15 | 11 | 0 | 57.7% |
| Source table | 3 | 2 | 0 | 60.0% |
| **all physics-internal** | **2,186** | **2,772** | **3** | **44.1%** |

The prose links are the ones that matter for reading. They are 50/50. A corpus written as a linear derivation would have a strong backward bias in prose; this one does not.

The 781 “body-layer” links used below are the non-Further-Reading links: 763 body, 15 summary, 3 source table. They are the links that carry the argument rather than the bibliography.

| measure | value |
|---|---:|
| body-layer forward links | 781 |
| distinct source→target pairs | 615 |
| source articles | 184 of 755 |
| articles with no body-layer forward link | 571 |
| target articles | 270 |
| links in the top 20 targets | 226 (29%) |
| links from the top 20 sources | 298 (38%) |
| articles with 1–2 forward links | 84 |
| articles with 3–5 forward links | 60 |
| articles with 6–10 forward links | 26 |
| articles with more than 10 forward links | 14 |

The concentration is real but not extreme. The problem is not that every article is a hub. It is that 14 articles carry more than ten forward links each, and the largest categories are net forward senders.

The menu gap distribution shows how far the jumps go.

| menu gap | body-layer links | cross-category |
|---|---:|---:|
| 1 | 75 | 0 |
| 2–5 | 132 | 0 |
| 6–20 | 172 | 44 |
| 21–50 | 115 | 79 |
| 51–100 | 90 | 80 |
| 101–200 | 41 | 38 |
| 201+ | 156 | 156 |

A gap of 1–5 is local reading. A gap of 50 or more is a long jump, often across several categories. There are 292 links with a gap of 50 or more; 156 of them jump more than 200 articles.

## 3. The Category Balance

The decisive table is the category balance. In this table “body” means body-layer (non-Further-Reading). “Forward out” is the number of body-layer links from a category to a later article; “forward in” is the number it receives from an earlier article. The last column is the net: positive means the category is a net sender, negative means it is a net receiver.

| category | articles | body out | body in | fwd out | fwd in | net fwd |
|---|---:|---:|---:|---:|---:|---:|
| BU / Programme | 27 | 49 | 38 | 44 | 10 | **+34** |
| BU / Relativity | 105 | 35 | 93 | 18 | 13 | +5 |
| BU / Action | 50 | 107 | 123 | 73 | 48 | **+25** |
| BU / Fluid Physics and Thermodynamics | 34 | 323 | 202 | 158 | 63 | **+95** |
| BU / Primordial Model | 29 | 173 | 138 | 104 | 53 | **+51** |
| BU / Vacuum Restructuring | 31 | 234 | 187 | 143 | 89 | **+54** |
| BU / Strong Force | 32 | 88 | 110 | 22 | 64 | **−42** |
| BU / Electroweak Force | 34 | 118 | 151 | 40 | 104 | **−64** |
| BU / Electromagnetism | 31 | 2 | 7 | 0 | 6 | −6 |
| BU / Relativistic Quantum Theory | 191 | 298 | 340 | 137 | 213 | **−76** |
| BU / Non-Relativistic Quantum | 85 | 20 | 27 | 1 | 18 | −17 |
| BU / Relativistic Non-Quantum | 28 | 7 | 1 | 0 | 0 | 0 |
| BU / Non-Relativistic Non-Quantum | 34 | 42 | 77 | 15 | 57 | **−42** |
| BU / Gravity and Cosmology | 44 | 54 | 56 | 26 | 43 | −17 |

**The pattern.** The early general and synthesis categories are net forward senders: Fluid +95, Symmetry +54, Primordial +51, Programme +34, Action +25. The detailed categories are net receivers: Relativistic Quantum Theory −76, Electroweak −64, Strong −42, Non-Relativistic Non-Quantum −42. This is a top-down order: the general claim is stated first, the detailed support later. It is a coherent pedagogical choice. It is also the source of the forward links you are seeing.

**Why the body counts are small in Relativity and Electromagnetism.** Further Reading is not uniformly distributed. Relativity has 365 Further Reading links and 35 body links; Electromagnetism has 123 Further Reading links and 2 body links. The body balance is a statement about argument links, not about total references. A category can be quiet in the body and still cite heavily in the bibliography.

**The Fluid outlier.** Fluid has 34 articles and 323 body-layer outbound links, 9.5 per article. No other category is close. Its first half states the general chain; its second half states the thermodynamic closure. Both halves cite instances and definitions that sit in Relativistic Quantum Theory or in the late Non-Relativistic Non-Quantum block. That is why Fluid alone contributes 158 forward links.

**What the balance cannot tell you.** A net-sender category may be a legitimate overview, and a net-receiver category may be a legitimate detail article. The balance shows direction, not error. The next sections separate the deliberate pointers from the load-bearing deferrals.

## 4. Where the Forward Links Are

### 4.1 The cross-category skips

A link “skips a category” when the target’s category is at least two positions later in the menu. There are 260 such body-layer links, from 79 source articles to 108 target articles. They are 33% of the 781 body-layer forward links. The top flows account for two thirds of them.

| flow | links | share | cumulative |
|---|---:|---:|---:|
| Fluid → Relativistic Quantum Theory | 73 | 28.1% | 28.1% |
| Vacuum Restructuring → Electroweak | 57 | 21.9% | 50.0% |
| Relativistic Quantum Theory → Non-Relativistic Non-Quantum | 22 | 8.5% | 58.5% |
| Fluid → Non-Relativistic Non-Quantum | 16 | 6.2% | 64.6% |
| Programme → Relativistic Quantum Theory | 11 | 4.2% | 68.8% |
| Vacuum Restructuring → Relativistic Quantum Theory | 9 | 3.5% | 72.3% |
| Action → Relativistic Quantum Theory | 6 | 2.3% | 74.6% |
| Fluid → Gravity and Cosmology | 6 | 2.3% | 76.9% |
| Primordial Model → Strong Force | 5 | 1.9% | 78.8% |
| Relativity → Relativistic Quantum Theory | 4 | 1.5% | 80.4% |

The first four flows are 65% of all category-skipping links. Two of them are the Fluid block; one is the Symmetry-to-Electroweak split; one is the Relativistic-to-Non-Relativistic limit. They are different problems and need different fixes.

### 4.2 The top forward-heavy articles

| article | idx | forward links | role | verdict |
|---|---:|---:|---|---|
| Why Biquaternions? | 2 | 33 | programme survey | exempt: overview |
| Three Gaps in the Standard Model | 266 | 23 | gap audit | exempt: audit/hub |
| The Relativistic Quantum Space as a Fluid | 182 | 22 | category introduction | exempt: roadmap |
| The Primordial Model: Four Lines, Fifteen Generators | 216 | 20 | model declaration | exempt: hub |
| The Data Boundary | 245 | 19 | corpus-wide data register | **split or link from the section** |
| The Standard Model: Content, Quantum Numbers | 259 | 17 | inventory | exempt: hub |
| The Invariant Density | 132 | 16 | section opener | examine: mostly same-section |
| The Quantisation Hub | 155 | 16 | explicit index | exempt: index |
| The Fifteen AXF Matrices of the Bosons | 230 | 15 | detail article | **trim: forward to the breaking** |
| The Local Entropy Current | 206 | 13 | ordinary article | **load-bearing: 706** |
| The Sector Hub | 271 | 13 | explicit index | exempt: index |
| Criterion for a Fluid Equation | 190 | 12 | general method | **load-bearing: 688–694** |
| Five Steps from a Lagrangian to Fluid Equations | 191 | 11 | summary/hub | exempt: hub |
| Curved Spacetime and the Biquaternion Framework | 711 | 11 | gravity opener | exempt: roadmap |
| The Wigner Function | 201 | 10 | bridge article | examine |
| The Local Thermal State of a Fluid | 203 | 10 | ordinary article | examine |
| Composite Systems and the Multi-Qubit Extension | 550 | 10 | hub | exempt: hub |
| Covariant Local Equilibrium and Tolman Temperature | 207 | 9 | ordinary article | **load-bearing: 450, 742** |
| The Parameter Count | 262 | 9 | audit/hub | exempt: audit |
| Representation Is a Function of Spin | 314 | 9 | bridge article | examine |

Fourteen articles carry more than ten forward links. Six are explicit surveys, indexes, or category introductions. The ordinary articles in the list are the ones to edit: 206, 190, 207, 230, 201, 203, 314.

### 4.3 The top late targets

The target side is more revealing. These are articles that receive body-layer links from much earlier sources.

| target | idx | category | body in | sources | earliest source | long-jump in | why it matters |
|---|---:|---|---:|---:|---:|---:|---|
| The Spin-Half Fluid of the Dirac Field | 450 | RQT | 22 | 13 | 2 | 14 | the spinor instance used by Fluid |
| The Quantum Stress Tensor of the Scalar Field | 523 | RQT | 18 | 14 | 182 | 14 | the stress tensor used by Fluid thermodynamics |
| The Nodal Set and Quantized Circulation | 524 | RQT | 18 | 15 | 2 | 12 | the nodal theorem used by Fluid and overview |
| The Clebsch Potentials and the Rank of the Vorticity | 694 | NRNQ | 14 | 11 | 184 | 10 | general vorticity result placed in a late limit |
| The Weak Sector Below $M_{\mathrm{VR}}$ | 318 | Electroweak | 10 | 7 | 229 | 10 | the weak half of the boson classification |
| Coarse-Graining and the Entropy Functional | 706 | NRNQ | 9 | 5 | 2 | 9 | the entropy functional used by the second law |
| The Spin-Zero Fluid | 519 | RQT | 14 | 7 | 182 | 9 | the scalar instance used by Fluid |
| The Klein–Gordon Equation in Polar Variables | 510 | RQT | 6 | 4 | 2 | 6 | the polar form used by Fluid |
| Electroweak Symmetry Breaking | 338 | Electroweak | 13 | 10 | 245 | 6 | the EWSB working-out used by the SM derivation |
| The Compact Sector Is $\mathfrak{u}(2)$ | 281 | Strong Force | 11 | 8 | 2 | 2 | the SU(3) ceiling, a foundational limit |
| The Dirac Equation in Polar Variables | 434 | RQT | 4 | 4 | 183 | 4 | the spinor polar form used by Fluid |
| The Gordon Decomposition | 471 | RQT | 6 | 5 | 2 | 1 | the current split used by Fluid |
| The Euler and Continuity Equations | 688 | NRNQ | 5 | 4 | 190 | 5 | general fluid machinery |
| The Equation of State and Barotropic Condition | 691 | NRNQ | 5 | 4 | 190 | 3 | general fluid closure |
| The Reverse Madelung Map | 692 | NRNQ | 6 | 5 | 190 | 3 | general fluid–wave correspondence |
| The Fluid–Wave Correspondence | 693 | NRNQ | 5 | 5 | 190 | 4 | general fluid–wave correspondence |
| Viscosity and the Rayleigh Function | 690 | NRNQ | 5 | 5 | 139 | 4 | general dissipation |

“Long-jump in” counts only sources at least 50 articles earlier. The total “body in” is larger because adjacent-category links are included.

## 5. Four Kinds of Forward Link

The 2,186 forward links are not one phenomenon. They divide into four kinds, and only the fourth is a defect.

### 5.1 Bibliographic: 1,405 links

These are Further Reading entries. They are 64% of all forward links and 41% of all Further Reading links. They are a bibliography, not a dependency. If you want zero forward links in the built page, convert these entries to plain text or split the bibliography into “before” and “after”. If you keep them, they should not be counted as a reading-order problem.

### 5.2 Hub and index pointers: the surveys and roadmaps

These are the explicit indexes: `why-biquaternions` (2), `the-quantisation-hub` (155), `the-sector-hub` (271), `the-relativistic-quantum-space-as-a-fluid` (182), `five-steps-from-a-lagrangian-to-fluid-equations` (191), and the category openers. Their forward links are their function. The menu comments say so: the Quantisation Hub is “the index of that distribution” and “every link below leads to the section that owns the article” (`the-quantisation-hub...md:7–9`); the Sector Hub is “one page for the question a sector reader asks” (`the-sector-hub...md:5–7`). Removing these links would break the navigation, not improve the order.

Two of these are orphans in the body graph. The Data Boundary (245), the Quantisation Hub (155), and the Sector Hub (271) have zero incoming body-layer links. They point forward but nothing points to them. They are entry points, not part of the chain. That is acceptable for an index. It is a problem for the Data Boundary, which is a rule that the section’s articles should cite.

### 5.3 General-to-instance pointers: the Fluid block

The Fluid category states a general chain and points to the per-carrier instances in Relativistic Quantum Theory. The menu’s own design note says the chain is stated at no particular group so that it specialises to the SU(4) instance (`physics.md:554–556`), and the audit of the Action category records the same “stated once, instanced per band” contract. The Fluid → RQT links are the largest block (73), but they are the intended architecture, not an accident. The reader jumps because the general article comes first. The fix is not to delete the links; it is to decide whether you want the general article first. If you do, a roadmap table at 182 is better than twenty scattered links. If you do not, the instances must come before the general chain, which is a category reorder.

### 5.4 Load-bearing deferrals

A load-bearing deferral is a specific article that uses a definition, a theorem, or a result that exists only in a later article. These are the real defects. They are not bibliography, not an index, and not a general-to-instance pointer. The next section lists the five clusters.

## 6. The Five Load-Bearing Deferrals

### 6.1 The entropy functional is defined after the second law that uses it

`The Local Entropy Current` (206) states the second law of the fluid. It says, in its own words, that the entropy functional and its monotonicity belong to `Coarse-Graining and the Biquaternion Entropy Functional` (706):

- `the-local-entropy-current.md:21`: “It does not absorb the entropy functional... That article owns the functional... its dependence on the biquaternion norm alone, its vanishing on the zero-divisor cone, and its monotonicity under coarse-graining. This article cites all of that and repeats none of it.”
- `the-local-entropy-current.md:97`: the state’s monotonicity is 706’s “and is cited here rather than re-derived.”
- `the-local-entropy-current.md:168`: “The functional and its monotonicity belong to [706].”
- `the-local-entropy-current.md:206`: “The functional of [706] is cited and not duplicated.”

This is not a bibliography entry. It is the foundation of the second law, and it sits 500 articles later. `The Two-Fluid Model` (212) then cites both 206 and 706 (`the-two-fluid-model-in-biquaternionic-form.md:23, 86, 96`), so the consumer is at 212 and one of its producers is at 706.

**Verdict:** move 706 before 206, or split the definitional sections (`§The State Space`, `§The Entropy Functional`, `§Monotonicity`) into an earlier article. The physical content is not in question; the proof order is.

### 6.2 The quantum-fluid instances are used before they are defined

`The Two-Fluid Model` (212) says what it cites and does not repeat: the stress-energy element is 523’s, the entropy current is 206’s, the equation of state is 205’s (`the-two-fluid-model-in-biquaternionic-form.md:23`). `The Thermodynamics of a Quantum Fluid` (213) says the three articles that “no longer open it” are 523, 450, and 524 (`the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.md:35`). The Fluid articles 201–213 are therefore consumers of 450, 523, and 524, all of which sit in Relativistic Quantum Theory.

The same pattern appears earlier. `The Current Algebra` (183) says the phase-as-coordinate statement “is developed for the scalar case in” 524 (`the-current-algebra.md:65`). `The Relativistic Quantum Space as a Fluid` (182) points to 519, 523, 524, 449, 450, 451, 452, 405, 406 for the instances (`the-relativistic-quantum-space-as-a-fluid.md:15–16`).

**Verdict:** move the instance block (450, 519, 523, 524, 510, 434, 471) before the Fluid thermodynamics articles that consume them, or add a “quantum-fluid instances” subsection at the start of the Fluid thermodynamics, before 201, that owns the definitions. The current order is general → consumer → instance.

### 6.3 The general fluid machinery is in the late non-relativistic limit

`Criterion for a Fluid Equation` (190) is a general method article. It links to `The Euler and Continuity Equations` (688), `The Equation of State and the Barotropic Condition` (691), `The Reverse Madelung Map` (692), `The Fluid–Wave Correspondence` (693), `The Clebsch Potentials` (694), and `Viscosity and the Rayleigh Function` (690). These six are in the Non-Relativistic Non-Quantum category at 688–694. The links are 5–6 per target and come from 190, 192, 193, 208, 211, and 214.

If 688–694 are strictly the classical limit, the forward pointer is legitimate: the general relativistic article points to its limit. But 190 is the criterion for a fluid equation, not a limit article. The audit cannot tell from links alone whether 190’s criterion is independent of 688–694. If it is independent, label the six as “the classical limit”. If it is not, the definitions must move into Fluid.

**Verdict:** check 190’s derivation. If it uses the Euler/continuity or Clebsch results, move those sections into Fluid. If not, add a scope sentence that says the six are the classical limit, and keep the links as limit pointers.

### 6.4 The compact-sector ceiling is in the Strong Force category

`The Compact Sector of the Biquaternions Is $\mathfrak{u}(2)$` (281) proves that the algebra reaches $\mathrm{SU}(2)$ and not $\mathrm{SU}(3)$. It is a theorem about $\mathbb{B}$, not about QCD. Its own introduction says it is the companion of `Non-Abelian Connections` (152) and `Instantons and Solitons` (219), and that the result is “a result, not a failure” (`the-compact-sector...md:3–16`). It sits in Strong Force / Generalities at 281.

It is cited from 11 body-layer links in 8 source articles: 2, 152, 260, 262, 264, 265, 269, 271. The earliest body source is `why-biquaternions` (2), which uses it for the programme’s ceiling. The early obstruction catalogue `What the Biquaternion Algebra Cannot Do` (12) names the ceiling in its no-go set but does not link it: “the ceiling is the result of *The Compact Sector...*” (`what-the-biquaternion-algebra-cannot-do...md:400`). The catalogue is at 12; the proof is at 281.

This is the clearest “should be before” case in the corpus. The ceiling is a foundational limit. The early catalogue’s formal entries O2 and O13 are proved where they stand, but the dedicated compact-sector theorem is the proof a reader needs for the no-go reading, and it is 269 articles later. A reader of the Limits section cannot verify that reading without jumping to Strong Force; a reader of Strong Force may think the group is derived until 281.

**Verdict:** move 281 to `Limits, Cost & Empirical Status`, after the obstruction catalogue (12), and link it from the catalogue’s no-go entry. Alternatively, move it to Action after `Non-Abelian Connections` (152), but the Limits placement is better because the result is a limit, not a gauge construction.

### 6.5 The Standard Model derivation is split across Vacuum Restructuring and Electroweak

The Vacuum Restructuring category (then named *Symmetry Breaking*) is “From the Primordial Model to the Standard Model.” It states the breaking and the SM content. But the low-energy electroweak working-out is in the Electroweak category:

- `The Weak Sector Below $M_{\mathrm{VR}}$` (318) is “the weak half of Classification of the Bosons, cut out so that the grid article stays about the grid” (`the-weak-sector...md:3–16`). It receives 10 body-layer links from 7 sources, earliest 229.
- `Electroweak Symmetry Breaking` (338) is “the full working-out that The Higgs Mechanism names as its own gap” (`electroweak-symmetry-breaking...md:3–14`). It receives 13 body-layer links from 10 sources, earliest 245.
- The Symmetry articles say “the computation is the subject of” 338 (`the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.md:179`, again at `:258`) and “their masses are computed below the transition, in” 318 (`the-mass-matrix-of-the-fifteen-connections.md:11`). The scalar-content article says the field “that waits for the electroweak scale” is 318 (`the-scalar-content-one-matrix-and-ten-survivors.md:24`).

The 57 links from Symmetry Breaking to Electroweak are the second-largest category-skipping flow. They are not a bibliography. They are the SM derivation’s missing half.

**Verdict:** move 318 into Symmetry Breaking after the boson classification (229) and before the scalar content (249); move 338 after 318 and before the Standard Model content (259). Alternatively, move the Electroweak category before Strong Force and before the “Standard Model content” articles. The first is surgical; the second changes the category order. The audit cannot tell whether the split is a presentation choice or a circular dependency. If the EW articles are independent transcriptions, the claim is merely split. If they use the SU(4) breaking as an input, the argument is circular. A referee pass should read the dependency direction, not just the links.

## 7. What Should Move

The table ranks the moves by the number of forward links they remove and by the conceptual payoff. “Body in” is the total number of body-layer links from earlier articles; “sources” is the number of distinct earlier source articles.

| target | now | proposed position | body in | sources | evidence | inbound forward links resolved |
|---|---|---|---:|---:|---|---:|
| The Compact Sector Is $\mathfrak{u}(2)$ | 281, Strong Force | Limits, after 12, or Action after 152 | 11 | 8 | catalogue line 400; intro 3–16 | 11 |
| Coarse-Graining and the Entropy Functional | 706, NRNQ | before 206, ideally Relativity informational after 125 | 9 | 5 | 206:21, 97, 168, 206 | 9 |
| The Weak Sector Below $M_{\mathrm{VR}}$ | 318, Electroweak | Symmetry Breaking, after 229, before 249 | 10 | 7 | 318:3–16; 249:24; 255:11 | 10 |
| Electroweak Symmetry Breaking | 338, Electroweak | Symmetry Breaking, after 318, before 259; or Electroweak before Strong | 13 | 10 | 338:3–14; 259:179, 258 | 13 |
| The Quantum Stress Tensor | 523, RQT | Fluid, before 212/213 | 18 | 14 | 212:23; 213:35 | 18 |
| The Nodal Set and Quantized Circulation | 524, RQT | Fluid, before 212/213 | 18 | 15 | 213:35; 183:65 | 18 |
| The Spin-Half Fluid | 450, RQT | Fluid, before 212/213 | 22 | 13 | 212:23; 213:35 | 22 |
| The Spin-Zero Fluid | 519, RQT | Fluid, before 212/213 | 14 | 7 | 182:15–16; 213:35 | 14 |
| The KG Polar Equation | 510, RQT | Fluid, before 206/212 | 6 | 4 | 190, 205, 206, 212 | 6 |
| The Dirac Polar Equation | 434, RQT | Fluid, before 207/211 | 4 | 4 | 183, 185, 207, 211 | 4 |
| The Gordon Decomposition | 471, RQT | Fluid, before 212 | 6 | 5 | 212:23 | 6 |
| Euler and Continuity | 688, NRNQ | Fluid, or label as the classical limit | 5 | 4 | 190, 192, 193 | 5 |
| Equation of State and Barotropic | 691, NRNQ | Fluid, or label as the classical limit | 5 | 4 | 190 | 5 |
| Reverse Madelung Map | 692, NRNQ | Fluid, or label as the classical limit | 6 | 5 | 190 | 6 |
| Fluid–Wave Correspondence | 693, NRNQ | Fluid, or label as the classical limit | 5 | 5 | 190 | 5 |
| Viscosity and Rayleigh | 690, NRNQ | Fluid, or label as the classical limit | 5 | 5 | 190, 208 | 5 |
| The Data Boundary register | 245, Symmetry | keep the rule; split the 16-row register to an appendix | 0 | 0 | 245:1–12, 38–62 | 19 |

The counts overlap: moving 523, 524, and 450 removes links from several of the same sources. The table is a priority list, not a sum.

**What not to move.** `The Carrier Roster` (133) is a deliberate division-of-labour case. Its introduction says the definitions are Relativity’s, the determination of spins is RQT’s, and “the division of labour is deliberate” (`the-carrier-roster...md:11`). The cross-category forward links to the determination (378) and the tensor-product closure (542) are not a defect; they are the roster’s scope boundary. The adjacent link to 134 is same-category. Leave it, or label the two long links as “determination” rather than “see”.

## 8. The Citation Cycle

The body-layer graph is not a DAG. A Tarjan pass finds 10 strongly connected components with more than one article. The largest contains **151 articles**, spans indices 2–742, and includes 12 of the 14 categories. It contains 438 of the 781 body-layer forward links (56%). The other nine components are small: 5 articles at 550–556, 4 at 241–244, and pairs at 195/204, 222/223, 321/325, 415/416, 461/462, 533/534, 535/536.

The giant component includes the core: `why-biquaternions` (2), the Action general articles (132–152), the Fluid general and thermodynamic articles (182–213), the SU(4) model (216), the Symmetry articles (245–271), the compact sector (281), the electroweak articles (318, 338), the RQT fluid instances (450, 523, 524), and the late fluid machinery (694). Removing any single hub does not break it. Removing `why-biquaternions` leaves 150 articles; removing the Data Boundary leaves 151; removing the compact sector leaves 150.

Two concrete cycles:

- `The Spin-Half Fluid` (450) → `The Nodal Set` (524) → `The Domain of the Polar Decomposition` (187) → `Why Biquaternions?` (2) → `The Spin-Half Fluid` (450).
- `The Compact Sector` (281) → `The Primordial Model` (216) → `The Scalar Content` (249) → `The Weak Sector Below $M_{\mathrm{VR}}$` (318) → `The Weinberg Angle` (309) → `Electroweak Symmetry Breaking` (338) → `The Standard Model Lagrangian` (260) → `Stress–Energy Conservation` (146) → `The Rung Dictionary` (141) → `Five Steps` (191) → `The Domain` (187) → `Why Biquaternions?` (2) → `The Compact Sector` (281).

These are citation cycles, not proof cycles. A “see also” back-link is enough to close one. The audit cannot certify that any cycle is logically circular. It can say that the corpus has no linear topological order at the body-link level, and that a reader following links can loop.

**Consequence for the “remove all forward links” goal.** You cannot remove all forward links by reordering. Inside the 151-article component, every order has forward edges. You must either cut links or accept that the component is a web. The menu order is one possible spine through the web; the body links are annotations on it.

## 9. What This Says About the Theory

The audit does not re-derive the physics and does not certify correctness. It reads the link structure. Four conclusions follow.

### 9.1 The order is synthesis-first, not derivation-first

The category balance shows the early categories are net senders and the detailed categories are net receivers. The corpus states the general result first and the detailed support later. This is a legitimate top-down pedagogy, but it has a cost: at the point where a claim is made, the reader cannot verify it. The cost is visible in the five deferrals above.

### 9.2 The SU(3) ceiling is a boundary, not a defect, but it is buried

The algebra reaches $\mathrm{SU}(2)$ and not $\mathrm{SU}(3)$. That is a precise, honest result. The presentation risk is that the proof sits in the Strong Force category, while the early programme uses it and the obstruction catalogue names it. A reader may think the strong group is derived until article 281. The fix is a move, not a rewrite. This is the single most important theory-presentation issue the audit found.

### 9.3 The Standard Model derivation is not self-contained at the point of claim

The Symmetry Breaking category says the SU(4) model returns the Standard Model. The electroweak content that makes the claim concrete — the weak sector, EWSB, the Weinberg angle, the W/Z masses, the anomalies, the CKM/PMNS matrices — is in the Electroweak category. The 57 links are the evidence. The audit cannot tell whether this is a split presentation or a circular argument. The check is a referee pass on the dependency direction: does any EW article use the SU(4) breaking as an input? If yes, the “derivation” is circular. If no, it is merely split. The audit flags the place; it does not settle the question.

### 9.4 The fluid thermodynamics is a set of modules with scattered owners

The Fluid thermodynamics articles are written as a modular chain: 206 owns the entropy current, 523 owns the stress tensor, 205 owns the equation of state, 706 owns the entropy functional, 450/524 own the spinor and nodal instances. Each article says what it “cites and does not repeat.” This is good modular writing. But the modules are not in dependency order. The consumer (212) is at 212; one producer (706) is at 706. The second law is stated before its functional. This is a proof-order inversion, not a physics error.

### 9.5 No contradiction was found in the links themselves

The audit found no physics-internal link that points to a missing physics article, no unresolved physics target, and no self-contradictory pair. The 151-article component is a citation web, not a contradiction. The defects are ordering defects. That is good news: they are fixable by moving articles and changing link policy, not by redoing the physics.

## 10. Recommendations

> **The ordered execution plan is §12.** This section gives the reasons; §12 gives the sequence, the exact menu edits, and the verification log. Sections 2–9 describe the baseline `6ee5793e6`; they are not rewritten after each move, and §12 records the deltas.

### 10.1 Choose the reading model first

The corpus cannot be both a strict linear treatise and a densely cross-linked web. The current menu is a linear order, but the body links are a web. The first decision is which one is primary.

- **Linear treatise.** Adopt the rule “no body-layer link that skips a category.” Remove or plain-text the 260 category-skipping links. Keep same-category forward links and adjacent-category links. This is the least destructive way to make the menu order authoritative.
- **Reference web.** Keep the links, but label them. Add a “forward” marker or a “see later” phrase in the prose, or a CSS class on the link. The reader then knows the jump is intentional. The audit’s counts become descriptive, not defects.
- **Hybrid (recommended).** Keep Further Reading and the explicit indexes; forbid category-skipping body links in ordinary articles; allow them only in hubs and in a “roadmap” block at the start of a category.

### 10.2 Apply the no-skip rule

The rule is mechanical and checkable:

> A body-layer link may point forward only to an article in the same category or in the immediately following category. A link that skips a category must be in Further Reading, in an explicit hub, or in a roadmap table.

The baseline violation list is the 260 rows in `audit-outbound-edges.tsv` with `category_gap >= 2`. The 79 source articles are the edit list. The top 10 sources account for 111 of the 260 (43%); the top 30 account for 196 (75%). Start with the largest sources: 2 (20 skips), 182 (19), 266 (12), 190 (11), 271 (11), 259 (9), 245 (8), 183 (7), 207 (7), 212 (7), 213 (7). The tail is long enough that the rule is easier to enforce than to fix article by article.

### 10.3 Move the five foundations

Do these in order. Each is a menu reorder, not an article rewrite, and each requires approval under the plan’s “do not modify the plan without approval” rule.

1. **281 → Limits, after 12.** Link it from the catalogue’s no-go entry at line 400. This makes the SU(3) ceiling visible before the strong-force category and removes 11 forward links.
2. **706 → before 206.** Put the entropy functional in the informational sector or at the start of the Fluid thermodynamics. This makes the second law verifiable at 206 and removes 9 forward links.
3. **318 and 338 → Symmetry Breaking.** Put 318 after the boson classification (229) and before the scalar content (249); put 338 after 318 and before the Standard Model content (259). Or move Electroweak before Strong Force. This makes the SM derivation self-contained and removes 23 forward links.
4. **450, 519, 523, 524, 510, 434, 471 → before the Fluid articles that consume them.** The cleanest version is a “quantum-fluid instances” subsection at the start of the Fluid thermodynamics, before 201, with the per-carrier definitions. This removes roughly 50–60 forward links, depending on overlap.
5. **688–694 → Fluid, or label as the classical limit.** Check 190’s derivation first. If it uses them, move them; if not, add a scope sentence and keep the links as limit pointers.

### 10.4 Convert optional pointers to plain text

Not every forward link is load-bearing. Many are “the case is worked in X” or “the companion article is Y”. Replace the Markdown link with the title in plain text, or with an italic title and no anchor. The prose still reads; the reader no longer jumps. This is the cheapest way to reduce the clickable forward graph without touching the menu.

Do not do this to a link that carries a definition. The sentence “the stress-energy element is [523]’s” is load-bearing; removing the link without moving 523 leaves the reader stranded. The audit’s `context_before` column is there to help decide.

### 10.5 Keep the bibliography and the indexes

Further Reading is 1,405 forward links. It is a bibliography. Removing it would be a loss, not a fix. If the concern is the built page’s link graph, split the bibliography into “Before” and “After” or “See also”, and let the reader see the direction. The Quantisation Hub, Sector Hub, and category introductions are indexes; keep them, but add a back-link from the section’s first article so they are not orphans.

### 10.6 Split the Data Boundary

The Data Boundary (245) is a rule for the section: it stands first by design (`physics.md:1337–1340`). Its 16-row data register is corpus-wide: it lists articles in Strong, Electroweak, RQT, and elsewhere. That is why it has 19 forward links and zero incoming links. Do not move the rule. Split the article: keep the three-category test and the five tests at 245, move the 16-row register to an appendix or to the Limits section, and link the register from the section’s articles. The rule stays where the menu says it belongs; the register stops being an orphan.

### 10.7 Add a guardrail (proposal only)

A build-time check can enforce the no-skip rule without changing any article. The check reads the same parse as this audit and fails if a body-layer link has `category_gap >= 2` and is not in an allowlist of hubs. The allowlist would contain 2, 155, 182, 191, 245, 271, and the category openers. The baseline is the TSV. This is a build-file change, so it needs approval; it is listed here as a proposal, not applied.

## 11. Method and Limits

**Parse.** Every `.md` in `articles_physics/` was read. Links of the form `](target.html)` were extracted with their section headings. Targets were resolved against the 755 slugs. The 778 maths links, 18 internal-other links, and 1 other-relative link were counted but excluded from the forward test.

**Order.** The index of an article is its position in `physics.md`. “Forward” means target index greater than source index. “Category gap” is the difference between the target’s H2 position and the source’s H2 position in the 14-category order. A gap of 0 is same-category; 1 is the next category; 2 or more skips at least one category.

**Section classes.** Further Reading is detected by the heading. Summary and Summary of Notation are separate. Source table is a table keyed by “source”. Everything else is body. The body-layer count (781) is all non-Further-Reading links; the body-proper count (763) excludes summary and source tables.

**SCC.** Tarjan’s algorithm on the body-layer graph, 755 nodes and 1,169 distinct edges (1,537 links with duplicate source→target pairs collapsed). The 151-article component is the largest; the graph has 591 components in total. The condensation has 329 edges, of which 134 point backward in menu order. The SCC is a citation graph, not a proof graph: a “see also” back-link is enough to join two articles.

**Context.** The `context_before` column in the TSV is the 220 characters before the link. The audit used it to distinguish “cites and does not repeat” from “see also”. It did not classify all 781 links semantically; the five deferrals are the ones where the context states the dependency explicitly.

**What the audit does not do.** It does not check the physics, the numerical correctness, or the consistency of the equations. It does not read the maths corpus’s order. It does not treat every forward link as a defect. It does not propose article rewrites beyond the scope sentences and the moves. It does not modify the plan.

**Reproducibility.** Baseline `6ee5793e6`. The parse and analysis scripts were transient in `/tmp/audit_out/` and are not part of the repository. The TSV is the durable output.

## 12. The Migration: Order of Operations and Log

### 12.0 Status and conventions

*Reading model chosen:* **linear with exemptions.** The menu order is the reading order; a body-layer forward link is allowed inside a category and into the next one; anything longer must be in Further Reading, in an allowlisted index, or written as plain text. **Two exemptions are structural and are named here rather than discovered later.** The first is the next-category window above. The second is the *directory article*: an article whose declared job is to enumerate a block — a framework, a criterion, a hub, a map — may link forward into the block it enumerates, because a directory that could not point would have no content. Thirteen directories carry 52% of the residual skips (§12.6), and the test that admits one is stated there: it points, and no skipping link points at it.

*Index convention.* Indices in this document are 0-based positions in the menu (the `data.json` convention); in §12 they are baseline indices unless the sentence says “now at”. The menu position is the index plus one, so article “206” is the 207th `<a>` in `physics.md`. The menu is edited by moving the anchor and its `<!-- -->` comment block as one paragraph; the corpus separates paragraphs by blank lines.

*Baseline of the log.* `6ee5793e6`. Sections 2–9 above are the baseline snapshot. The counts in this section come from a re-parse of `articles_physics/*.md` against the menu, and reproduce the baseline to within one link (the audit's `data.json` parse and this one differ on a handful of links with titles or anchors).

### 12.1 The order of operations

| # | step | why here | status |
|---:|---|---|---|
| 1 | Decide the model: linear-with-exemptions or web-with-labels | everything downstream depends on it | **done** — linear with exemptions |
| 2 | Package 2: the three free moves (706 before 206; 281 after the catalogue; 434/471 placed with the instances) | mechanical, reversible, no category surgery | **done** (two menu moves; the third is folded into Package 3, see below) |
| 3 | Package 4: split 259–271 out of Symmetry Breaking into “The Standard Model Assembly”, placed after Electroweak and before Electromagnetism | largest single gain; 8 articles to re-point; subsumes the 318/338 problem | **done** for the structure (13 articles, 2 new `###`, new `##` comment, 2 rewritten comments); 14 body pointers in 9 articles left as the re-point backlog |
| 4 | Package 3: the quantum-fluid instances block (450, 510, 519, 523, 524, 434, 471) into Fluid, after 191 | depends on 706 having moved first | **held** — the seven articles are members of the RQT spin matrices; see §12.7, item 3 |
| 5 | Package 5: The Data Boundary — moved whole into the Assembly head, not split (§12.5) | it is the only zero-inbound rule in the corpus, so the move costs nothing | **done** (717/224/251 → 703/213/240) |
| 6 | Package 1: the no-skip rule, its exemption class, and the residual triage | last, because the earlier steps delete most of its work | **partly** — rule and exemption class stated (§12.0, §12.6); 102 residual links classified, not rewritten |
| 7 | Verify: recompute the three numbers | closing gate | **done** — 703 / 213 / 240 after Package 5; the “0 skips” half of this step is withdrawn in §12.7 |

### 12.2 Package 2, applied

Five edits, all reversible, all in `physics.md` except two one-clause article fixes.

1. **The compact-sector theorem (281) moved from Strong Force / Generalities to the Limits section, immediately after the obstruction catalogue (12).** The article is now at index 13, not 281. The `### Limits, Cost & Empirical Status` section comment does not exist, so no comment was rewritten; the Strong Force category comment still says the sector states the ceiling, which remains true because *Quantum Chromodynamics as the Residual of SU(4): The SU(3) Wall, Restated* restates it in place.
2. **The entropy functional (706) moved from Non-Relativistic Non-Quantum / Focus on informational aspects to Fluid / The State and Its Functionals, immediately after *The Free-Energy Functional at Finite Temperature*.** It is now at index 197. The subsection comment gained a clause naming it and saying it is the second law that *The Local Entropy Current* cites rather than re-derives.
3. **The catalogue now links the ceiling.** `what-the-biquaternion-algebra-cannot-do…md:400` wrote the theorem’s title in italics with no anchor; the no-go entry now links it. With the theorem at 13 and the catalogue at 12, the link is backward.
4. **The entropy article now names its category.** `coarse-graining…md:23` said the von Neumann and POVM material belongs to “the informational subcategory of the sibling quantum category”. That phrase was true of the article’s old home in Non-Relativistic Non-Quantum; in Fluid there is no sibling quantum category, so it now reads “the informational subcategory of *Relativistic Quantum Theory*”.
5. **The third “free” move was not performed.** 434, 471 and the five instance articles are already ordered 434 < 450 < 471 < 510 < 519 < 523 < 524, so “next to the instances” is a no-op on its own; it only has content together with the block move of Package 3. Performing it now would have left the instances split across two categories while the machinery that consumes them stayed at 201–213.

**The one accepted regression.** The compact-sector article cites the SU(4) model. With the theorem at 13 and the model at 218, that citation is now a forward link and a category skip. This is the predicted cost of the move (as proposed: 281 cites only 216, so it adds one forward link); the alternative is to leave the ceiling at 281, which costs ten forward links and leaves the programme citing a theorem the reader cannot reach. The net is 17 resolved against 1 created. If the single link is unacceptable, it can be plain-texted; the sentence at `the-compact-sector…md:205` names the article, so the prose survives without the anchor.

**A constraint discovered, and now a rule for the remaining steps.** 133 article files use positional language (“the preceding article”, “the next article in the category”). The sharpest instance is `the-equation-of-state-in-biquaternion-form.md:164`: “the next article in the category, [The Local Entropy Current]”. That is why 706 was inserted upstream, after the free-energy functional, and not between 205 and 206. **Rule: never insert an article between two articles joined by a “next/preceding article” sentence.** Any further move must be checked against the positional sentences of its new neighbours; a grep for `next article|preceding article|previous article|following article` in the two neighbours is the check.

### 12.3 Package 4, applied

The split was sitting in the menu already: the block 259–271 is exactly two `####` subsections, *The Standard Model, Audited* (259–267) and *What the Sectors Inherit* (268–271), both under `### From the Primordial Model to the Standard Model`. They were cut whole and re-headlined as `###` under a new `##` category:

```
## Biquaternion Universe The Standard Model Assembly   (after Electroweak, before Electromagnetism)
  ### The Standard Model, Audited      9 articles   (now 330–338)
  ### What the Sectors Inherit         4 articles   (now 339–342)
```

Edits: one new `##` block with a comment in the menu’s style; two `####` promoted to `###`; the Symmetry Breaking `##` comment rewritten (it enumerated the audit and the inheritance, and its “in seven steps” count no longer held); the `### From the Primordial Model to the Standard Model` comment rewritten (“one transition at M_{\mathrm{VR}} and one audit” → “one transition at M_{\mathrm{VR}}”, with a pointer to the Assembly). The Symmetry category now ends at the heavy sector and closes on the force content, the leptoquark sector and the Goldstone mode, all of which stayed.

**Residual: 14 body pointers from 9 articles now cross into the Assembly from three or more categories back.** They are the re-point backlog, not a defect of the split:

| source | idx | links | target | where |
|---|---:|---:|---|---|
| reading-an-extra-component (Gürsey) | 16 | 1 | low-energy phase | L93 |
| the-excitation-ladder-theory-of-flavour | 225 | 1 | number of generations | L50 |
| classification-of-the-bosons-in-the-primordial-model | 231 | 1 | algebras of the two sectors | L243 |
| the-15-axf-matrices… | 233 | 1 | quantum numbers below the breaking | L465 |
| the-data-boundary | 247 | 4 | register rows | L48, 49, 57, 58 |
| charge-quantisation-from-the-fourth-line | 253 | 1 | quantum numbers below the breaking | L124 |
| the-threshold-scales | 259 | 1 | hierarchy problem | L90 |
| the-heavy-sector-below-its-threshold | 260 | 2 | connection below the breaking | L23, 80 |
| the-lagrangian-and-quantum-chromodynamics | 275 | 2 | content; assembled Lagrangian | L15, 29 |

Sixteen further body links into the Assembly come from Electroweak articles; those are adjacent-category and allowed. The eight intra-Assembly forward links are the hub structure and are allowlisted in Package 1. The four Data Boundary rows are the case for Package 5: the register belongs with the articles whose values it lists, which is what the split of 245 does. The remaining ten are one-sentence pointers and can be plain-texted in italics, the corpus’s convention for an unlinked mention.

### 12.4 Verification after Packages 2 and 4

Like-for-like, same parser, old menu against new menu, with the article files as they now stand:

| measure | baseline | after Package 2 | after Package 4 | total delta |
|---|---:|---:|---:|---:|
| body-layer forward links | 781 | 765 | 717 | −64 |
| category-skipping body links (gap ≥ 2) | 261 | 252 | 224 | −37 |
| long jumps (menu gap ≥ 50) | 293 | 281 | 251 | −42 |
| distinct body edges | 1,165 | 1,165 | 1,165 | 0 |
| forward edges | 615 | 605 | 568 | −47 |
| articles | 755 | 755 | 755 | 0 |
| SCCs | 590 | 590 | 590 | 0 |
| giant SCC | 152 | 152 | 152 | 0 |

**Package 2, account by link.** Seventeen body links became backward: 10 to the compact-sector theorem, from *Yang–Mills Equation*, *The Standard Model and the Lagrangian*, *What a Group Can Accept*, *The Parameter Count*, *The Landau Pole* (×2), *The Hierarchy Problem* (×2), *The Algebras of the Two Sectors* (×2); and 7 to the entropy functional, from *The Local Entropy Current* (×4), *The Nodal Set*, *The Quantum Stress Tensor*, *The Two-Fluid Model*. One link was created, the theorem’s citation of the SU(4) model.

**Package 4, account by link.** Sixty-seven body links became backward: 42 into Electroweak and 25 into Strong, which is the substance of §9.3 — the assembly was citing the sectors it summarizes, and the move reverses the direction. Nineteen links were created: 17 from Electroweak articles now citing the assembly that follows them, 2 from Strong. Net −48. The Electroweak links are adjacent-category and legal under the model; this is the intended shape, a sector citing the assembly that counts it.

The giant SCC is unchanged, as expected: the moves resolve local deferrals, not the web. New positions of the articles named in this section: 281 → 13, 706 → 197, *The Local Entropy Current* 206 → 208, *The Two-Fluid Model* 212 → 214, *The Primordial Model* 216 → 218, *The Quantum Stress Tensor* 523 → 524, *The Nodal Set* 524 → 525, the Assembly 330–342.

### 12.5 Package 5, applied as a move

**Not split.** The Data Boundary was going to be cut in two: the rule in place, the register elsewhere. Reading it whole showed the cut would destroy the article. The register is not an appendix to the rule; it is the evidence for the article's own two counts — *two articles claim, sixteen print a strength* — which the `## Summary` repeats, which the `## The Checks` table verifies row by row, and which the `## Summary of Notation` names. A split leaves one article asserting a count and another holding the list that justifies it, and the checks table then checks nothing. A second reason: an article whose only content is a sixteen-row table has no claim of its own, and every article in this corpus argues one.

**Moved instead.** The whole article left Symmetry Breaking, with its `### The Rule of the Section` heading, and became the opening of *The Standard Model Assembly*, ahead of *The Standard Model, Audited*. The register belongs where the values are printed, and that is the assembly: five of its sixteen rows are assembly articles. The article had no inbound link from any other article (checked against all 755 files), so the move costs nothing upstream — the only reference to it was its menu entry.

| measure | before Package 5 | after Package 5 |
|---|---:|---:|
| body-layer forward links | 717 | **703** |
| category-skipping body links | 224 | **213** |
| long jumps (gap ≥ 50) | 251 | **240** |

Two clauses were rewritten, both in the article: “This part keeps one coupling statement” → “The corpus keeps one coupling statement”, and the notation row that placed the coupling article “in this part” → “in the Symmetry Breaking part”. Both were true before the move and false after it.

Tested and rejected, with the measurements that rejected them:

| move | forward | skips | long | judgement |
|---|---:|---:|---:|---|
| nothing (baseline) | 703 | 213 | 240 | — |
| 305, *The Weak Sector Below $M_{\mathrm{VR}}$*, into Symmetry | 704 | **205** | 235 | **rejected**: the article is the head of the Electroweak category's carrier census — the weak spectrum first, then $W$, $Z$ and $W_R$ at spin one, the fermions at spin one half, the Higgs at spin zero. Eight skips are the price of that census, and the census is the better design. |
| 183, *The Relativistic Quantum Space as a Fluid*, into RQT | 705 | 213 | 242 | **rejected**: five Fluid articles cite it; it is the framework they are instances of. |
| the whole Fluid category after RQT | **643** | **156** | 189 | **rejected on physics, not on numbers**: it is the largest gain available anywhere (−57 skips) and it inverts the corpus's own claim. The fluid is primary; the quantum theory is the quantised case of it. This table is the clearest evidence that the skip count is not a fitness score. |
| the whole Fluid category after Electromagnetism | 695 | 150 | 243 | rejected for the same reason. |

### 12.6 What the 213 skips are made of

The residual is not a long tail of carelessness. Half of it is thirteen articles of one kind, and the kind is deliberate.

| article | idx | skips | what it is |
|---|---:|---:|---|
| why-biquaternions | 2 | 19 | the corpus map, first article of the menu |
| the-relativistic-quantum-space-as-a-fluid | 183 | 19 | the framework of the twenty-five RQT articles |
| criterion-for-a-fluid-equation | 191 | 11 | the criterion the fluid derivations satisfy |
| the-sector-hub | 342 | 8 | the four sector answers compared |
| the-current-algebra | 184 | 7 | the algebra the quantum treatment runs on |
| covariant-local-equilibrium-and-tolman-temperature | 209 | 7 | the thermodynamic framework for the quantum case |
| the-thermodynamics-of-a-quantum-fluid (status) | 215 | 7 | the status of the derivation, enumerated |
| the-quantisation-hub | 156 | 6 | the sixteen articles that import the promotion |
| the-wigner-function-in-biquaternionic-form | 203 | 6 | the phase-space route, enumerated |
| the-two-fluid-model | 214 | 6 | the two-fluid case, enumerated |
| the-15-axf-matrices-of-the-bosons-in-detail | 232 | 5 | every matrix, every boson, its role |
| five-steps-from-a-lagrangian-to-fluid-equations | 192 | 5 | the recipe, stated before its instances |
| the-two-scales-of-the-field | 189 | 5 | the two densities, defined before use |

Thirteen articles carry 111 of the 213 skips (52%). Every one of them is a **directory**: its job is to say what exists and where it is worked out. Not one of them receives a skipping link from another article, which is what a directory looks like — it points, and is not pointed at. A rule that forbade a directory to point forward would forbid directories. These are the exemption class named in §12.0, and the test that admits them is the one they pass: a directory is not itself summarized by anything further down the menu.

The other 102 skips sit in 62 articles, between one and four each. Their shape:

| flow | links | reading |
|---|---:|---|
| RQT → Non-Relativistic Non-Quantum Approximation | 20 | the approximations follow the exact theory; forward by construction |
| Fluid → RQT | 13 | the fluid derivation is completed in the quantum treatment; a deferral, not an inversion |
| Vacuum Restructuring → Electroweak | 8 | the carrier census pointers of §12.5 |
| Fluid → Non-Relativistic Non-Quantum | 6 | the fluid picture's non-relativistic case |
| Relativity → RQT | 4 | the same |
| Symmetry Breaking → the Assembly | 4 | the re-point backlog of §12.3 |
| everything else | 47 | one or two per article, spread over eleven flows |

**The finding the numbers support.** No major theory flaw is hidden by the forward links: the audit of §§2–9 found no missing physics target, no unresolved link and no self-contradictory pair, and the residuals above are organisational, not physical. What the forward links *did* hide was two real ordering faults, and both were found and fixed by reading, not by counting: the assembly citing the sectors it summarizes (§9.3, fixed by Package 4), and the coupling rule sitting in the section whose values it governs (§12.5, fixed here). The pattern to watch is not “a link points later” but “a summary points forward at the thing it summarizes”, because that is the signature of an article placed before its own material. The hub articles escape that test: they summarize a *block* they are not part of, and they are cited by nothing that skips.

### 12.7 The blocking problems

Five things the audit cannot settle alone, and each is stated with the number that makes it a decision rather than a preference.

**1. The 176-link triage is a reading task, not a counting task.** Each link needs one judgement: does the source sentence *use* the target, or *mention* it? A move fixes a use; plain text fixes a mention; an allowlist entry admits a ledger. The classification in §12.6 narrows it to 62 articles and four flows, but the per-sentence reading of 102 links is the author's work or a delegated pass with the author's intent stated first. **Blocked on intent, not on tooling.**

**2. Where the rule lives.** The corpus has eleven conventions articles and none of them is about links: they are algebra, products, norms, elements, frames, matrices, operators, indices, units and concepts. The no-skip rule is a rule of composition, and its natural home is a twelfth conventions article — *Link and Reading-Order Conventions* — which would be article 756, needing a menu slot in the conventions block and a full article in the house format. **Not written: adding a conventions article is an editorial decision about the corpus's front matter, not a fix to a link.** The rule stands in §12.0 of this audit until that decision is taken.

**3. Package 3 (the fluid instances) cannot be done as stated.** The seven articles are cells of the RQT spin matrices (§12.5 of the earlier draft, and the measurements above): the spin-0 fluid cell holds eight articles and four of them are on the list; the spin-½ fluid cell would lose its only entry. A split is the only route — each article would give up its “instance” half to a Fluid article and keep its “method” half — and that is seven articles rewritten, not seven menu lines moved. **Blocked on effort, and the gain is 25 links.**

**4. “Zero skips” is not attainable, and chasing it damages the corpus.** The Fluid-after-RQT move gives 156 skips and the wrong physics. The 305 move gives 205 skips and breaks a census. The honest target is: 111 hub skips declared exempt, 102 residual skips triaged link by link, and a number that stops falling while the design is still improving. **A metric that rewards inverting the ontology is the wrong metric**, and the audit records that rather than the target it printed before.

**5. What a split cannot fix.** An article split helps when its own sections belong in different places. Only one article in the corpus answers that test — 305, whose *The Bidoublet Extension* half belongs with the $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ article and whose weak-spectrum half belongs to the transition. The seam is real and the split is clean, and it buys eight links. **Not done here: it costs a new article of substance for a 4% gain on one flow, and the census it would empty is the argument of its own category.**

### 12.8 What this audit did not touch

No build file, no template, no `PLAN.md`, no git operation, no deploy folder. Files changed: `physics.md` (two Package 2 moves, the Assembly category with its `##` comment, the Data Boundary block moved with its heading, four comments rewritten or extended) and three articles — the catalogue’s one link, the entropy article’s one clause, the Data Boundary’s two positional clauses. The audit files themselves are in `articles_internal/audits/`, which is gitignored. Backups of the two pre-migration states are outside the repository (`/tmp/physics.md.bak`, `/tmp/physics.p2.md`).

## Appendix A. Top Forward Sources

| rank | idx | article | forward | category | role |
|---:|---:|---|---:|---|---|
| 1 | 2 | Why Biquaternions? | 33 | Programme | survey |
| 2 | 266 | Three Gaps in the Standard Model | 23 | Symmetry | audit |
| 3 | 182 | The Relativistic Quantum Space as a Fluid | 22 | Fluid | introduction |
| 4 | 216 | The Primordial Model | 20 | Primordial | declaration |
| 5 | 245 | The Data Boundary | 19 | Symmetry | register |
| 6 | 259 | The Standard Model Content | 17 | Symmetry | inventory |
| 7 | 132 | The Invariant Density | 16 | Action | section opener |
| 8 | 155 | The Quantisation Hub | 16 | Action | index |
| 9 | 230 | The Fifteen AXF Matrices | 15 | Primordial | detail |
| 10 | 206 | The Local Entropy Current | 13 | Fluid | consumer |
| 11 | 271 | The Sector Hub | 13 | Symmetry | index |
| 12 | 190 | Criterion for a Fluid Equation | 12 | Fluid | general method |
| 13 | 191 | Five Steps from a Lagrangian to Fluid Equations | 11 | Fluid | summary |
| 14 | 711 | Curved Spacetime and the Biquaternion Framework | 11 | Gravity | opener |
| 15 | 201 | The Wigner Function | 10 | Fluid | bridge |
| 16 | 203 | The Local Thermal State of a Fluid | 10 | Fluid | consumer |
| 17 | 550 | Composite Systems and the Multi-Qubit Extension | 10 | RQT | hub |
| 18 | 207 | Covariant Local Equilibrium and Tolman Temperature | 9 | Fluid | consumer |
| 19 | 262 | The Parameter Count | 9 | Symmetry | audit |
| 20 | 314 | Representation Is a Function of Spin | 9 | Electroweak | bridge |

## Appendix B. Top Late Targets

The table in §4.3 is the full list used by the audit. The raw in-degree for every target can be computed from the TSV by grouping on `target_idx`.

## Appendix C. The Edge List

`articles_internal/audits/audit-outbound-edges.tsv` has 781 rows and 13 columns:

| column | meaning |
|---|---|
| `source_idx` | menu index of the source article |
| `source_category` | source H2 |
| `source_slug` | source file stem |
| `source_title` | source H1 |
| `target_idx` | menu index of the target |
| `target_category` | target H2 |
| `target_slug` | target file stem |
| `target_title` | target H1 |
| `menu_gap` | target index minus source index |
| `category_gap` | category position difference; 0 same, 1 next, 2+ skips |
| `section` | section heading in which the link appears |
| `link_text` | the anchor text |
| `context_before` | 220 characters before the link |

Filter `category_gap >= 2` for the 260 category-skipping links. Filter `menu_gap >= 50` for the 292 long jumps. Filter `section` not containing “Further Reading” is already applied; the TSV is the body-layer set.

## Appendix D. The Category Flow Matrix

The full body-layer flow matrix, from source category (row) to target category (column), can be regenerated from the TSV. The top rows are in §4.1. The matrix is not printed here because it is 14×14 and the top ten flows are the actionable part.

---

*End of audit. No article was modified. The next step, if approved, is the menu reorder in §10.3 and the no-skip edit list in §10.2.*
