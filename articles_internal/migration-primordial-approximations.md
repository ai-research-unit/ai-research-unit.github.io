# __Migration Primordial: Dissolving the Five Approximation Categories__

## Status

Internal working note, 2026-12-04. Not an article, not in a menu, not built. Written before the migration; the execution is recorded below. Until then no corpus file was touched.

**The five categories go.** *Tree Level*, *WKB and Eikonal*, *Derivative Cut*, *Mean Field*, *Large-Coupling Corner* ($5$ categories, $25$ articles). They are not five topics. They are **limits 1–5 of the phase's nine limits**. The nine-limit structure is in `articles_internal/approximations-of-the-primordial-phase.md` §2; the menu's *Approximations* section carries seven of the nine headings, and the two it lacks are the two the old categories still own.

**The request says "those 3 categories" and lists 5.** This note covers the 5 listed.

### Executed, 2026-12-04

The plan below was carried out in `physics.md` and `physics_simplified.md`. The five `##` categories are gone. The *Approximations* section of the Primordial Model now carries the nine limit headings, and the five limits the old categories owned are populated:

| limit | statement articles now under it |
|---|---|
| classical | `the-one-error-bar-the-phase-cannot-own`, `the-tree-level-action-…` |
| short-wavelength | `epsilon-is-one-over-gamma-beta-…`, `the-adiabatic-action-…`, `the-adiabatic-field-equations-…` |
| low-energy | `the-truncated-action-…`, `the-quantum-apparatus-of-the-truncated-theory-…` |
| mean-field | `the-mean-field-action-…`, `the-mean-field-gap-equation-…` |
| strong-coupling | `a-bound-is-not-an-error-bar-…`, `the-large-coupling-action-…` |

The worked instances went to the parent block of the same name: field equation (T2, D2), diagram (W3, M3, L3), instanton (L2), fluid (T4, W4, D4, L4), thermodynamics (T5, W5, D5, M4, M5, L5). *The Solutions* and *The Applications* stay empty: T2 is an equation article, so it stands under *The Field Equation* and not under *The Solutions*, the one deviation from the P-code table below. T3 is not linked anywhere (it self-describes as a copy of the band's rules); the file stays in `articles_physics/` and is therefore still served, but no menu carries it. The stale self-references in the migrated articles were changed from "this category" to "this series", and the five-category bookkeeping paragraph in `the-static-corner-used-and-never-named` was rewritten to the nine limits.

**There is no "stay as a top-level category" verdict.** Every article has one of two ends: **T**, it transfers into a named limit or a named parent section, or **D**, it drops and its reason and pointer are written here. Of the $25$ articles: **$18$ transfer entire, $6$ transfer in named sections, $1$ drops entire.** At idea level: **$27$ unique clusters transfer, $26$ duplicate clusters drop.**

## The Plan

1. **Rename, do not re-think.** Merge each old category into the *Approximations* section under its limit heading. The mapping is one-to-one and is fixed by §2 of the internal note:

| # | Old category | Limit | Small parameter | Already in the menu? |
|---:|---|---|---|---|
| 1 | Tree Level | The classical limit | $\varepsilon_{\mathrm{cls}}\to0$ | yes, as a top-level category |
| 2 | WKB and Eikonal | The short-wavelength limit | $\varepsilon_{\mathrm{ad}}\to0$ | yes, as a top-level category |
| 3 | Derivative Cut | The low-energy limit | $p/\Lambda\to0$ | **no heading in *Approximations*** |
| 4 | Mean Field | The mean-field limit | $1/N\to0$ | **no heading in *Approximations*** |
| 5 | Large-Coupling Corner | The strong-coupling limit | $1/g_4\to0$ | yes, as a top-level category |
| 6 | — | The decoupling limit | $E/\mu_\Xi\to0$ | yes |
| 7 | — | The trace-mode limit | $\mu_\Xi/(\mu_\Xi+4\mu_s)\to0$ | yes |
| 8 | — | The high-temperature limit | $\mu_\Xi/T\to0$ | yes |
| 9 | — | The homogeneous limit | $\partial^2/m^2\to0$ | yes |

2. **Add the two missing headings.** The *Approximations* section currently names the classical, short-wavelength, strong-coupling, decoupling, trace-mode, high-temperature and homogeneous limits. It has **no low-energy heading and no mean-field heading**, because the two old categories still carry those limits. Merging the categories means adding *The low-energy limit: $p/\Lambda\to0$* and *The mean-field limit: $1/N\to0$* to that section.

3. **Pour each block into the block of the same name.** The five old categories are a second copy of the Primordial Model's block sequence — action, field equations, apparatus, fluid, thermodynamics. Their **worked instances** go to the parent section of the same name ($P$-codes below); their **limit statements** go to the limit heading ($A$-codes below). This is the same rule the `migration-standard-approximations.md` note used for the Generic Model.

4. **Drop the duplicates.** Twenty-six idea-clusters are already stated in the parent or in the new ten approximation articles. They are listed with pointers and are not re-printed.

## The Receiving Codes

| Code | Receiver | State |
|---|---|---|
| **A-CLASS** | *Approximations* → The classical limit: $\varepsilon_{\mathrm{cls}}\to0$ | `the-one-error-bar-the-phase-cannot-own` |
| **A-SHORT** | *Approximations* → The short-wavelength limit: $\varepsilon_{\mathrm{ad}}\to0$ | `epsilon-is-one-over-gamma-beta-the-corner-that-prints-another-corner-s-number` |
| **A-LOW** | *Approximations* → The low-energy limit: $p/\Lambda\to0$ | **heading to add**; old D3 is the statement article |
| **A-MEAN** | *Approximations* → The mean-field limit: $1/N\to0$ | **heading to add**; old M1 is the statement article |
| **A-STRONG** | *Approximations* → The strong-coupling limit: $1/g_4\to0$ | `a-bound-is-not-an-error-bar-the-weight-above-strong-coupling` |
| **A-DEC / A-TRACE / A-HIGH / A-HOMO** | The four new limits | already populated; receive nothing from the five old categories |
| **A-REF** | The nine, refused and unnamed | already populated; receives nothing from the five old categories |
| **P-DENS** | Primordial Model → *The Density and the Action from the Force* | populated |
| **P-FEQ** | Primordial Model → *The Field Equation* | populated |
| **P-SOL** | Primordial Model → *The Solutions* | **empty slot** |
| **P-APP** | Primordial Model → *The Applications* | **empty slot** |
| **P-DIAG** | Primordial Model → *The Diagram and the Cross Section* | populated |
| **P-EFF** | Primordial Model → *The Effective Theory* | populated |
| **P-INST** | Primordial Model → *The Gauge Promotion, the Anomaly and the Axioms* | populated |
| **P-FLUID** | Primordial Model → *From the Element to the Fluid Equations* | populated |
| **P-THERMO** | Primordial Model → *From the Fluid Equations to the Thermodynamic Equations* | populated |

**What "not elsewhere" means here.** A claim is unique only if no **live Primordial Model article** — the parent or one of the new ten approximations — states it. A link is not a statement. A **particular-case** article is not counted as a statement of the Primordial Model's content: a case is a deletion of rows, and its solution set is a different system's. The exception is a generic identity that transfers unchanged (the Ostrogradsky theorem, the Van Vleck determinant, the Korteweg stress), and those are named in the duplicate tables. The archived `articles_internal/archives/Approximations/` versions are not live statements and are not destinations: they are the old drafts the new ten articles supersede. The `articles_physics_simplified/` twins are the same statement in another dress and are not counted separately.

---

## Category A: Tree Level (5 articles)

*Limit 1, the classical limit $\varepsilon_{\mathrm{cls}}\to0$.*

### Unique residue

| # | Idea | n | Extent | End | Where | Why there |
|---|---:|---|---|---|---|---|
| TA1 | **The four corrections the classical limit deletes are not rows**: the running, the one-loop potential, the trace anomaly and the zero-point sum; the first three shift terms the closure already has, the fourth adds an absent term. | 2 | **sections**: T1 §*What "Tree" Removes*; T5 §*Four Corrections That Are Not Rows* | **T** | **A-CLASS**, fold into `the-one-error-bar-the-phase-cannot-own` as *What the limit deletes* | the new article owns the borrowed error bar, not the list of what the limit removes; the row/non-row distinction is the limit's own statement |
| TA2 | **The classical field equations and their four exact families**: one sourced Yang–Mills equation, one covariant matrix wave equation, sixteen first-order Weyl systems; the trace direction $\Xi=c\,\mathbb 1$ reduces the scalar equation to one scalar equation; the four families are the gauge sector alone (sourceless Yang–Mills, exact but not closed-form), the scalar sector alone (the force-free scalar problem), the fermions alone (free Weyl), and fermions in a fixed scalar background (exact for that background, not the coupled system); the coupled system has no closed-form solution because the quartic and the covariant derivatives obstruct it. | 1 | **article** (T2) | **T** | **P-SOL**, as the article the empty slot asks for | the menu's *The Solutions* slot is empty and asks for the classical solution set; T2's "tree level" is the classical action's equations, so these are the full system's classical solutions and not a case; it supplies the four-family structure and the vacuum, constant, plane-wave and homogeneous-roll instances, while the soliton is P-INST's |
| TA3 | **The vacuum fluid chart**: the polar frame degenerates at $\Xi=0$, so the velocity is a gauge artefact and the twelve frame directions carry no physics; the connection's curvature remains the only fluid object with content — vorticity without velocity. | 1 | **sections**: T4 §*The Chart at the Vacuum* and §*The Vorticity* | **T** | **P-FLUID**, section of `su4-fluid-equations-from-the-primordial-action` or a companion | the parent fluid article evaluates at the below-VR condensate; the $\Xi=0$ degeneration is not there |
| TA4 | **The stratification mass vanishes for a state reason, not because $g_4=0$**: the weight $(\rho_k-\rho_l)^2$ vanishes at the vacuum, so the six heavy vectors are light without the coupling being switched off; the phase keeps $62$ degrees of freedom and nothing is eaten. | 1 | **section**: T4 §*The Stratification Mass* | **T** | **P-FLUID**, section | two zeros that look alike are separated; the parent states the mass formula but not the vacuum verdict |
| TA5 | **The equation of state collapses four pressures to two**: three traceless directions at $\mu_\Xi$ and the trace at $\mu_\Xi+4\mu_s$, with the twelve frame directions joining the traceless value, because the Hessian at the origin is two blocks and the quartics contribute nothing. | 1 | **section**: T4 §*The Equation of State* | **T** | **P-THERMO**, section | the four-label pressure structure is the parent's; the two-block collapse at $\Xi=0$ is the vacuum instance |
| TA6 | **The tree thermal state is a free gas of the two-mass spectrum**, exact at the corner's order; relativistic at high $T$ and a two-step crossover at $T\sim M_X$; the trace is filled by the masses alone. | 1 | **sections**: T5 §*The Free Energy of the Corner* and §*The Two-Mass Gas* | **T** | **P-THERMO**, as the classical-limit instance | the parent thermo states the closure and refuses the temperature; this is the one exact thermal instance with a spectrum |

### Dropped because already elsewhere

| # | Idea | n | Extent | End | Pointer | Why it drops |
|---|---:|---|---|---|---|---|
| TA7 | The eleven rows at their tree values; the density as written | 1 | section (T1) | **D** | `the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants`; `the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion` | the rows are printed there; the tree reading adds no row |
| TA8 | Sixteen masses from two numbers: fifteen at $\mu_\Xi$, one at $\mu_\Xi+4\mu_s$ | 1 | section (T1) | **D** | `the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter`; `the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third`; `the-primordial-potential-one-symmetric-minimum-above-m-c` | stated with the same numbers and the same two-block derivation |
| TA9 | The quartic is the square of the triple: $g_{AAAA}=g_{AAA}^{2}$ | 1 | section (T1) | **D** | `the-gauge-self-couplings-above-m-c-aaa-aaaa-and-the-eighty-brackets` §*The Quartic Vertex* and §*Why This Is One Force* | the parent states the relation and its testable ratio |
| TA10 | One coupling matched, fourteen free; the Yukawa tie $y'=\tfrac14y$ leaves eight free | 1 | section (T1) | **D** | `the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row`; `the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase`; `universal-constants-of-the-primordial-model-structural-theorems-the-removable-angle-theta-four-and-fifteen-undetermined-parameters` | the constant ledger is the parent's |
| TA11 | The error bar $\alpha_4/\pi=1.85\%$ at $M_X$, $0.53\%$ at $M_P$ | 1 | section (T1) | **D** | `the-one-error-bar-the-phase-cannot-own`; `the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion` | already the subject of the new classical-limit article. **Note:** $0.0135/\pi=0.43\%$, not $0.53\%$; the new article uses $0.43\%$. Do not propagate the old number |
| TA12 | The tree apparatus is the band's apparatus: seven vertex types, sixteen scalar propagators, no loop | 1 | **article** (T3) | **D** | `the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen` | restates the parent heading for heading; a corner that changes no vertex has no apparatus of its own |
| TA13 | The exchange survives at full strength; covariant continuity, self-transporting vorticity, no conserved combination of the fifteen currents | 1 | sections (T4) | **D** | `su4-fluid-equations-from-the-primordial-action` | the parent's exact statements, not the corner's |
| TA14 | $g_*=60$, $p=\varepsilon_{\mathrm{den}}/3$, the free gas of quanta | 1 | section (T5) | **D** | `the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill` (M4, which survives at P-THERMO); `the-primordial-fluid-thermodynamics-above-m-c-four-label-pressures-one-trace-and-the-temperature-the-action-does-not-supply` | M4 states the gas and the parent thermo already links M4 as the vacuum instance; T5's copy adds only $g_*=60$, which M4 prints |
| TA15 | The linearised spectrum $15+1$ and the vanishing fermion mass matrix at the vacuum | 1 | sections (T2) | **D** | `the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter` | the tree spectrum and the fermion verdict are the parent's |

**Verdict.** $1$ article transfers entire (T2 → P-SOL); $3$ transfer in sections (T1, T4, T5); $1$ drops entire (T3). The category survives as **A-CLASS**, with one folded section (TA1), the solution article in P-SOL, the fluid sections in P-FLUID and the thermal sections in P-THERMO.

---

## Category B: WKB and Eikonal (5 articles)

*Limit 2, the short-wavelength limit $\varepsilon_{\mathrm{ad}}\to0$.*

### Unique residue

| # | Idea | n | Extent | End | Where | Why there |
|---|---:|---|---|---|---|---|
| WB1 | **The eikonal functional from the action**: one substitution $A e^{2\pi iS/h}$ gives $(\partial S)^2=V'(A)/A$ for the phase and $\partial\cdot(A^2\partial S)=0$ for the amplitude squared; the potential enters the eikonal as an effective mass; the transport equation is current conservation; the error is $\partial^2A/A$, not $\alpha_4/\pi$; the commuting wave is the exact island; the three failures — caustics, interference and back-reaction — are named and bounded. | 1 | **article** (W1) | **T** | **A-SHORT**, companion article | the new short-wavelength article explicitly cites this article and says it does not re-derive it; the two equations are the limit's working tools |
| WB2 | **Sector-by-sector Hamilton–Jacobi and transport**: the scalar is exact on the trace direction because the identity commutes; the fermion is exact given the ray; the connection is exact for a commuting wave and only leading order otherwise; the dividing line is the commutator, not the coupling; the exchange term is quadratic in the amplitude and carries no gradient; the fermion's conserved helicity is the truncation's (the Pauli term is dimension five), not the corner's. | 1 | **article** (W2) | **T** | **A-SHORT**, companion article | the parent has no WKB reduction; the commutator/coupling distinction is the article's own |
| WB3 | **The semiclassical propagator and the eikonal phase shift**: the Van Vleck determinant, one semiclassical propagator, one phase shift; no new vertex, ghost or gauge parameter; the phase shift is nonzero above $M_{\mathrm{VR}}$ because the potential is the scalar's own six-term potential, and below it would be the condensate's. | 1 | **article** (W3) | **T** | **P-DIAG** (apparatus) and **A-SHORT** (phase shift) | the general Van Vleck object is in `the-quantum-apparatus-of-classical-mechanics-the-action-without-an-amplitude`; the primordial phase shift is not |
| WB4 | **The adiabatic fluid**: the internal velocity becomes a base gradient, so the flow is potential and its circulation is quantised ($2\pi n/m$); the material derivative belongs to the phase and not to the frame; the sound speed of the quartic is $c_s^2=\mu_\Xi+4\mu_s+6\Lambda_4A^2$; continuity keeps the exchange. | 1 | **article** (W4) | **T** | **P-FLUID** (fluid reading) and **A-SHORT** (limit) | the parent fluid is internal and has no material derivative; the corner's base-valued flow and its sound speed are new |
| WB5 | **The adiabatic thermodynamics**: the chemical potential is exact and on shell; the transport equation is the number current, not $\nabla\cdot s$; the two senses of *adiabatic* coincide at small Knudsen number; the relaxation time is a loop quantity, so the corner cannot name or verify the number. | 1 | **sections**: W5 §*Where the Two Words Meet*, §*Their Solutions* | **T** | **P-THERMO**, section | the identification $\mu_{\mathrm{chm}}=-\partial_{t'}S$ is already a dedicated article; the transport-versus-entropy distinction and the Knudsen boundary are unique |

### Dropped because already elsewhere

| # | Idea | n | Extent | End | Pointer | Why it drops |
|---|---:|---|---|---|---|---|
| WB6 | The chemical potential is the phase's frequency, $\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_\mu$ | 1 | section (W5) | **D** | `the-chemical-potential-is-the-phases-frequency` | the dedicated article states the identification, the constants, the holonomy and the Gibbs–Duhem reading |
| WB7 | The free-field eikonal phase is $e^{ip\cdot x}$, a number and not a path-ordered matrix | 1 | section (W3) | **D** | `the-eikonal-phase-of-a-free-propagator-a-line-and-not-a-path-ordered-matrix` | the free case has no connection to order; the parent article is the general statement |
| WB8 | The ray limit is exact for a plane wave and wrong by $\varepsilon_{\mathrm{ad}}$ for a packet | 1 | section (W1/W3) | **D** | `the-ray-limit-of-a-free-field-is-exact-for-a-plane-wave-and-wrong-by-epsilon-for-a-packet` | the free-field statement is the parent's; the primordial phase shift is the unique half (WB3) |
| WB9 | The Van Vleck determinant as a general object | 1 | section (W3) | **D** | `the-quantum-apparatus-of-classical-mechanics-the-action-without-an-amplitude` | stated there; only its evaluation on the primordial potential is new |

**Verdict.** All $5$ articles transfer entire. W1–W4 remain companion articles under **A-SHORT**; W3 also feeds **P-DIAG**, W4 also feeds **P-FLUID**, and W5's surviving sections go to **P-THERMO** with its chemical-potential section dropped.

---

## Category C: Derivative Cut (5 articles)

*Limit 3, the low-energy limit $p/\Lambda\to0$.*

### Unique residue

| # | Idea | n | Extent | End | Where | Why there |
|---|---:|---|---|---|---|---|
| DC1 | **The cut's absences are not all the cut's**: the ledger $11=19-1-1-6$, where the cut gives seventeen rows and the six ledger zeros give eleven; the vector mass is the *group's* (forbidden by the shift), the linear term the *ledger's* (forced by stationarity at $\Xi=0$), the fermion mass the *ledger's* (declined), and the three cubics and the fifth quartic the *ledger's* (declared zero by evenness); the cut's own absence is only the operators above dimension four. | 1 | **section**: D1 §*Three Kinds of Absence, and Only One Is the Cut's* | **T** | **A-LOW**, section or folded into D3 | the census prints the ladder $19\to18\to17\to11$; it does not separate the cut's absences from the group's and the ledger's |
| DC2 | **The truncated equations' order and initial data**: two second-order systems and one first-order pair; two initial data per bosonic component and one per fermionic; the fifteen Gauss laws are first class and remove thirty of the sixty; only $\operatorname{tr}F^3$ raises the order and is the Ostrogradsky ghost; the equivalence *dimension four, renormalisable, order at most two*. | 1 | **article** (D2) | **T** | **P-FEQ** (the equations) and **A-LOW** (the cut) | the parent has no order count and no ghost argument; the general Ostrogradsky theorem does not apply it to this content |
| DC3 | **The truncated apparatus and the unpaid $\Lambda$**: the cut removes no vertex at dimension four; the operators above it would be new vertices with a $1/\Lambda$ each; the only error is $(E/\Lambda)^2$; the phase cannot evaluate it. | 1 | **article** (D3) | **T** | **A-LOW**, as the heading's statement article | the menu explicitly assigns Corner 3's unpaid $\Lambda$ to this article; it is the one old article the new structure names as a carrier |
| DC4 | **The truncated fluid and the Korteweg stress**: two derivatives and no gradient stress, so the pressure depends on the labels alone; the first excluded operator adds $\sigma_{ij}=(\kappa/\Lambda^2)(\partial_i\partial_j\rho-\delta_{ij}\partial^2\rho)$; the fourth-order equation, the growing mode and the Ostrogradsky instability are one absence; the truncation is what makes the fluid well posed; the two gradient expansions are kept apart. | 1 | **article** (D4) | **T** | **P-FLUID** (fluid) and **A-LOW** (cut) | the parent fluid is exact and second order; the Korteweg stress and the instability are the cut's own |
| DC5 | **The truncated thermodynamics and the surface tension**: the equation of state is a polynomial stopping at $\rho^4$; integrability is automatic and the sound speed algebraic; the first excluded operator is a capillary term, a total derivative in the bulk and a surface tension $\sigma_{\mathrm{srf}}=\int dn\,\kappa(\partial_n\rho)^2$ at a wall; $\kappa$ is declared and not computed. | 1 | **article** (D5) | **T** | **P-THERMO** (thermo) and **A-LOW** (cut) | the parent thermo has no polynomial truncation and no capillary term |

### Dropped because already elsewhere

| # | Idea | n | Extent | End | Pointer | Why it drops |
|---|---:|---|---|---|---|---|
| DC6 | The census ladder $19\to18\to17\to11$ and the six declared zeros | 1 | section (D1) | **D** | `the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written` | the parent prints the ladder and the six warrants; D1's compressed $11=19-1-1-6$ is the same arithmetic |
| DC7 | The derivative expansion is the tower; the eleven rows are $\Gamma$'s leading term; the dimension-six classes | 1 | sections (D1/D3) | **D** | `the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion` §*The Derivative Expansion Is the Tower* and §*The Tower at This Rung* | the parent states the identity and lists the classes, including $\operatorname{tr}F^3$ |
| DC8 | Ostrogradsky's theorem in general: a third derivative gives a ghost | 1 | section (D2) | **D** | `ostrogradsky-or-why-no-rung-goes-past-two-derivatives` | the general theorem is there; only its application to the primordial cut is new (DC2) |
| DC9 | The Korteweg stress in a generic fluid | 1 | section (D4) | **D** | `the-reverse-madelung-map-fluid-to-nonlinear-wave`; `the-equation-of-state-and-the-barotropic-condition` | the generic fluid identity is the parent's; the primordial truncation's coefficient and instability are new (DC4) |

**Verdict.** $4$ articles transfer entire (D2–D5); $1$ transfers in one section (D1). The category survives as **A-LOW**, with D3 as the statement article, D2 in P-FEQ, D4 in P-FLUID and D5 in P-THERMO.

---

## Category D: Mean Field (5 articles)

*Limit 4, the mean-field limit $1/N\to0$.*

### Unique residue

| # | Idea | n | Extent | End | Where | Why there |
|---|---:|---|---|---|---|---|
| MF1 | **The large-$N$ effective potential**: $\frac{V}{N}=\mu_\Xi u+\mu_s w+(\lambda_1+\lambda_2)u^2+\lambda_3uw+\lambda_4w^2$ with $u=\operatorname{tr}\bar\Xi^2/N$ and $w=(\operatorname{tr}\bar\Xi)^2/N^2$; $\operatorname{tr}\Xi^4$ factorises at leading order, so the four quartics become three combinations and $\lambda_1$ merges with $\lambda_2$; $1/N=1/4=25\%$. | 1 | **article** (M1) | **T** | **A-MEAN**, as the heading's statement article | the parent effective action states that the mean-field series is a truncation of $\Gamma$; it does not print the potential, the two invariants or the $25\%$ |
| MF2 | **The gap equation is trivial at every order by parity**: $V(-\Xi)=V(\Xi)$ makes the origin stationary term by term, so no correction moves the saddle and no mass is generated; the fluctuations carry two self-energies (the $15+1$ pattern survives at order $1/N$); the fermions stay massless because their mass matrix is linear in the mean field, so the vanishing is at the vertex and not in the loop. | 1 | **article** (M2) | **T** | **A-MEAN**, companion article | the triviality is the mean-field version of the phase's three verdicts; the two-self-energy tensor statement is new |
| MF3 | **The mean-field apparatus**: one saddle at the origin, one fluctuation operator, two self-energies, a propagator obtained by shifting $\mu_\Xi$ and $\mu_\Xi+4\mu_s$; no new vertex and no new diagram; a gas of quanta, not a condensate. | 1 | **article** (M3) | **T** | **P-DIAG** (apparatus) and **A-MEAN** (limit) | the parent has the tree apparatus; the shifted-mass propagator at the large-$N$ saddle is new |
| MF4 | **The mean-field fluid**: the trace identity $\varepsilon_{\mathrm{den}}-3p=4V-\sum_i\dot\Xi_i^2$ is exact for the scalar sector, and the fifteen connections and eight Weyl fields are traceless; the gas has $p=\varepsilon_{\mathrm{den}}/3$, $g_*=30+16+\tfrac78\cdot16=60$, $62-60=2$; the state space is the two-invariant plane, and the equation of state lives on it as a surface. | 1 | **article** (M4) | **T** | **P-THERMO**, as the vacuum gas instance | the parent thermo already links this article as "the instance ... at the vacuum"; it is load-bearing, not a restatement |
| MF5 | **The mean-field thermodynamics**: $u$ and $w$ as two densities; the pressure on a two-invariant surface; consistency and integrability hold by construction; determinacy fails at $1/N=25\%$; the equation of state is exact at the origin and quarter-accurate away from it. | 1 | **article** (M5) | **T** | **P-THERMO**, companion article | the closure's tests are the parent's; the explicit $25\%$ determinacy failure is the mean-field instance |

### Dropped because already elsewhere

| # | Idea | n | Extent | End | Pointer | Why it drops |
|---|---:|---|---|---|---|---|
| MF6 | The mean-field series is a large-$N$ truncation of $\Gamma$; the large-$N$ cut and the loop cut are different | 1 | section (M1) | **D** | `the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion` §*The Mean-Field Series as a Truncation of $\Gamma$* | the parent states the inclusion and the two-cut distinction |
| MF7 | The mean field reproduces the $0.0570\lambda_1^2$ coefficient | 1 | section (M1) | **D** | `the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion`; `the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components` | the parent states the agreement as evidence that the number is not a scheme artefact |
| MF8 | The mean field is zero because $\mu_\Xi>0$ and the vacuum is symmetric | 1 | section (M1) | **D** | `the-primordial-potential-one-symmetric-minimum-above-m-c` | the symmetric minimum and its condition are the parent's |

**Verdict.** All $5$ articles transfer entire. The category survives as **A-MEAN**, with M1 as the statement article, M3 also in P-DIAG, and M4–M5 in P-THERMO.

---

## Category E: Large-Coupling Corner (5 articles)

*Limit 5, the strong-coupling limit $1/g_4\to0$.*

### Unique residue

| # | Idea | n | Extent | End | Where | Why there |
|---|---:|---|---|---|---|---|
| LC1 | **The Euclidean bound**: $S_E\ge(2\pi/\alpha_4)\lvert n\rvert$, with equality on (anti-)self-dual fields; the weight is $e^{-2\pi/\alpha_4}$ and the bound is what makes the sector a topological one. | 1 | **section**: L1 §*The Euclidean Action and the Topological Term* | **T** | **A-STRONG**, section of `a-bound-is-not-an-error-bar-the-weight-above-strong-coupling` | the new article states the bound's role as a bound; the inequality and its saturation belong with it |
| LC2 | **The one-instanton measure prefactor**: $(2\pi/\alpha_4)^{2N}=(2\pi/\alpha_4)^8$ lifts the exponential by sixteen orders at $M_X$ and twenty-one at $M_P$; the contributions are $1.7\times10^{-31}$ and $8.3\times10^{-182}$; the corner's range $10^{-47}$–$10^{-202}$ is the *exponential's* range and must be labelled so. | 1 | **section**: L1 §*The Weight, Its Prefactor, and the Two Ends of a Window* | **T** | **A-STRONG**, fold into `a-bound-is-not-an-error-bar-the-weight-above-strong-coupling` | the new article explicitly says it does not say what multiplies the weight; this is the missing factor |
| LC3 | **The BPST transcription and the sixteen-leg vertex**: self-duality is a first-order equation whose solutions solve the second-order one, and it is not the equation of motion; the BPST configuration in an $\mathrm{SU}(2)$ subgroup saturates the bound; the transcription is exact as algebra and imported as topology; sixteen zero modes make a sixteen-leg 't Hooft vertex at dimension twenty-four; the moduli are parameters of a solution and not a condensate. | 1 | **sections**: L2 §*Self-Duality*, §*The BPST Solution*, §*Sixteen Zero Modes* | **T** | **P-INST**, companion article | the parent gives the instanton, its action and its moduli, but not the BPST coordinate form or the dimension-twenty-four sixteen-leg vertex; the no-scalar case has eight fermion zero modes, not sixteen legs |
| LC4 | **The apparatus refusal**: the measure needs the running coupling at $1/\rho$, and there is no sixteen-leg vertex at dimension four; a gas of instantons is a sum over sectors, not a set of diagrams; the corner supplies a weight, sixteen moduli and an angle that rotates away, none of which is a Feynman rule. | 1 | **article** (L3) | **T** | **A-STRONG** and **P-DIAG** | the parent instanton has the measure's running but not the apparatus verdict; the refusal is the limit's own statement |
| LC5 | **The dilute gas as a fluid**: self-duality makes the vorticity its own dual; the Chern–Simons integral takes values in $8\pi^2\mathbb Z$, so the helicity is quantised; there is no condensate, no velocity, no density and no stratification; the diluteness parameter is $\sim10^{-31}$ at $M_X$; the trace stays zero identically; the energy is the corpus's open sum; the units interact through the sixteen-fermion vertex and the dipole force. | 1 | **article** (L4) | **T** | **P-FLUID**, companion article | the parent fluid has a helicity term but no quantised instanton-gas reading; the fluid variables and the refusal are new |
| LC6 | **The dust thermodynamics**: one unit's stress vanishes identically for a self-dual field, so $\varepsilon_{\mathrm{den}}>0$, $p=0$, $w=0$; $w=-1$ is excluded twice, by the stress's structure and by the absence of any $\theta$ dependence; a pressure would need the moduli measure's volume dependence, which is the running at $1/\rho$ and therefore the loop cut's. | 1 | **article** (L5) | **T** | **P-THERMO**, companion article | the parent thermo has no instanton-gas equation of state; the $w=0$-not-$-1$ argument is new |

### Dropped because already elsewhere

| # | Idea | n | Extent | End | Pointer | Why it drops |
|---|---:|---|---|---|---|---|
| LC7 | The sixteen moduli split $4$ translations $+1$ dilatation $+11$ orientations | 1 | section (L1) | **D** | `the-su4-instanton-a-matrix-transcription-outside-the-algebra` §*The Moduli* | the parent prints the table and derives $8+3=11$ |
| LC8 | $\theta_4$ rotates away because the eight Weyl fields are massless | 1 | section (L1/L2) | **D** | `the-su4-instanton-a-matrix-transcription-outside-the-algebra` §*The Anomaly Makes $\theta_4$ Removable, Not Physical* | the parent states the axial rotation, the invariant $\bar\theta_4$ and the absence of an axion |
| LC9 | $S_{\mathrm{inst}}=8\pi^2/g_4^2=2\pi/\alpha_4$ and $e^{-S}$ | 1 | section (L1/L2) | **D** | `the-su4-instanton-a-matrix-transcription-outside-the-algebra`; `a-bound-is-not-an-error-bar-the-weight-above-strong-coupling` | the number and its two readings are the parent's and the new strong-coupling article's |
| LC10 | The algebra cannot hold the instanton: dimension, topology, bundle | 1 | section (L2) | **D** | `the-su4-instanton-a-matrix-transcription-outside-the-algebra` §*Why the Algebra Cannot Hold It* | the parent's three arguments, in the same order |
| LC11 | The measure $d\rho/\rho^5$ with the running coupling at $1/\rho$ | 1 | section (L1) | **D** | `the-su4-instanton-a-matrix-transcription-outside-the-algebra` §*The Action and Its Size* | the parent states the density and the largest-size cutoff |
| LC12 | The BPST action $8\pi^2/g_4^2$ and the sixteen collective coordinates | 1 | sections (L2) | **D** | `the-solutions-of-the-no-scalar-case` §*The Instanton* and §*The Instanton, in Coordinates* | the no-scalar case states the BPST action and the $4+1+11$ split; only the sixteen-leg vertex is new (LC3) |

**Verdict.** $3$ articles transfer entire (L3–L5); $2$ transfer in sections (L1, L2). The category survives as **A-STRONG**, with LC1–LC2 folded into the new bound article, LC3 in P-INST, LC4 also in P-DIAG, LC5 in P-FLUID and LC6 in P-THERMO.

---

## Totals

| Category | Articles | T entire | T sections | D entire | Unique clusters | Duplicate clusters |
|---|---:|---:|---:|---:|---:|---:|
| Tree Level | 5 | 1 (T2) | 3 (T1, T4, T5) | 1 (T3) | 6 | 9 |
| WKB and Eikonal | 5 | 5 | 0 | 0 | 5 | 4 |
| Derivative Cut | 5 | 4 (D2–D5) | 1 (D1) | 0 | 5 | 4 |
| Mean Field | 5 | 5 | 0 | 0 | 5 | 3 |
| Large-Coupling Corner | 5 | 3 (L3–L5) | 2 (L1, L2) | 0 | 6 | 6 |
| **Total** | **25** | **18** | **6** | **1** | **27** | **26** |

The $27$ unique clusters are the whole of what the five categories add to the corpus. The $26$ duplicates are not re-printed anywhere; the pointers above are the replacement.

## The Shape After Migration

Labels in this table are the old articles (T1–T5, W1–W5, D1–D5, M1–M5, L1–L5); the idea codes TA/WB/DC/MF/LC are used only in the audit tables above.

| Limit heading | Statement article | Worked instances |
|---|---|---|
| The classical limit | `the-one-error-bar-the-phase-cannot-own`; T1/T5's *four corrections* section folded in | T2 (P-SOL), T4 (P-FLUID), T5 (P-THERMO) |
| The short-wavelength limit | `epsilon-is-one-over-gamma-beta-the-corner-that-prints-another-corner-s-number` | W1, W2 (companions); W3 (P-DIAG); W4 (P-FLUID); W5 (P-THERMO) |
| The low-energy limit | old D3 (the unpaid $\Lambda$); D1's taxonomy folded in | old D2 (P-FEQ), old D4 (P-FLUID), old D5 (P-THERMO) |
| The mean-field limit | old M1 | old M2 (companion); old M3 (P-DIAG); old M4–M5 (P-THERMO) |
| The strong-coupling limit | `a-bound-is-not-an-error-bar-the-weight-above-strong-coupling`; L1's bound and prefactor folded in | old L2 (P-INST); old L3 (P-DIAG); old L4 (P-FLUID); old L5 (P-THERMO) |
| The decoupling, trace-mode, high-temperature and homogeneous limits | the four existing articles | none from the old categories |
| The nine, refused and unnamed | the three existing articles | none |

## Remarks

1. **The stale menu comment.** The *Approximations* section still says "The slugs below are fixed; no article is written yet." All ten slugs exist. The same section still names only seven limits and leaves low-energy and mean-field to the old top-level categories. Both sentences need to change when the five categories are merged.

2. **The $0.53\%$ / $0.43\%$ discrepancy.** T5 prints $\alpha_4/\pi=0.53\%$ at $M_P$ in both its scope and its checks; T1 prints $0.53\%$ in its summary sentence but $0.43\%$ in its own error-bar line and table. With $\alpha_4(M_P)=0.0135$, the number is $0.43\%$. `the-one-error-bar-the-phase-cannot-own` and `a-bound-is-not-an-error-bar-the-weight-above-strong-coupling` use $0.43\%$. The transfer must use $0.43\%$ and the old articles should not be quoted.

3. **The $9.0\times10^{-48}$ / $1.1\times10^{-47}$ discrepancy.** The new bound article and L1 use $9.0\times10^{-48}$ at $\alpha_4=0.058$; the parent instanton article uses $1.1\times10^{-47}$ at $\alpha_4=0.0581$. The difference is the third digit of $\alpha_4$, not a different formula. The migration should carry one value and one $\alpha_4$; LC2's prefactor table already uses the $0.058$ column.

4. **The one article that is more than a duplicate.** T3 is the only entire drop. Its one distinctive sentence — that a corner changing no vertex has no apparatus of its own — is a corollary of the parent's Feynman-rules article and does not need a separate home.

5. **The one heading that must not be emptied.** D3 carries Corner 3's unpaid $\Lambda$ by name in the menu comment. It is the only old article the new structure explicitly nominates, and it must survive as the low-energy heading's statement article.

6. **What is not in this note.** The four new limits (#6–#9) and the refusals receive nothing from the five old categories. Their content is in `articles_internal/approximations-of-the-primordial-phase.md` and in the ten existing articles. The archived `articles_internal/archives/Approximations/` drafts are superseded and are not migrated.
