# Dimensional sweep — slice 3 (token inventory)

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

Read-only inventory of the 49 articles of sweep slice 3. No article was edited, no file created or removed except this report.

**Snapshot.** Measured 2026-12-06 21:18:28–2026-12-06 21:18:28 local time against the working tree as it stood then; md5 of all 49 files is in §6.3. One file, *the-hierarchy-problem-and-naturalness.md*, was edited by another process at 21:16:35 during this audit and now declares the Original Planck Units; it is counted in its post-edit state, in which it holds no unit at all. The earlier draft of this report (415 units in 42 files) was taken before that edit and is superseded by the numbers below.

**Counting rule (same as slices 1–2).** One occurrence = one `\mathrm{...}` token in math. An exponent written after the closing brace is folded into the token (`\mathrm{GeV}^2` → `GeV^{2}`); an exponent written inside the brace gives the same token, so both spellings aggregate. A composite such as `\mathrm{J\,m^{-3}K^{-4}}` counts once. A `\mathrm{...}` whose content is a *label* is not a unit and is not counted in parts 1, 3 or 4.

**Base.** The 49 files hold **2182** `\mathrm` occurrences: **2044** braced and **138** unbraced (`\mathrm d`, `\mathrm K`, …). Of these, **355** are real units inside `\mathrm{}` (part 1), **77** are unit-lookalike symbols (part 2), and **1612** are ordinary labels and words. Two further real units sit in `\text{...}`.

**Totals.** `\mathrm`-borne real units: **359** occurrences in **41** files (355 braced + 4 unbraced `\mathrm K`), plus 2 in `\text{}`. Units written outside math: **208** bare (part 5.1) and **4** hybrid (part 5.2). Articles carrying no unit of any kind: 8 (part 3).

## 1. Totals table

| token | occurrences | files |
|---|---:|---:|
| `\mathrm{TeV}` | 64 | 7 |
| `\mathrm{GeV}` | 50 | 19 |
| `\mathrm{MeV}` | 31 | 14 |
| `\mathrm{kg}` | 28 | 7 |
| `\mathrm{m}` | 23 | 7 |
| `\mathrm{K}` | 22 | 4 |
| `\mathrm{m^{-3}}` | 18 | 3 |
| `\mathrm{GeV^{2}}` | 13 | 4 |
| `\mathrm{eV}` | 13 | 9 |
| `\mathrm{s^{-1}}` | 9 | 3 |
| `\mathrm{keV}` | 7 | 3 |
| `\mathrm{J\,m^{-3}}` | 6 | 3 |
| `\mathrm{J}` | 5 | 3 |
| `\mathrm{m^{-1}}` | 5 | 2 |
| `\mathrm{GeV^{-1}}` | 4 | 1 |
| `\mathrm{J\,m^{-3}K^{-4}}` | 4 | 2 |
| `\mathrm K` (unbraced) | 4 | 2 |
| `\mathrm{cm}` | 4 | 1 |
| `\mathrm{eV\,cm^{-3}}` | 4 | 2 |
| `\mathrm{kg\,m^{-3}}` | 4 | 2 |
| `\mathrm{GeV^{4}}` | 3 | 1 |
| `\mathrm{J\,m^{-3}K^{-1}}` | 3 | 2 |
| `\mathrm{m\,s^{-1}}` | 3 | 1 |
| `\mathrm{s}` | 3 | 2 |
| `\mathrm{GeV^{-2}}` | 2 | 2 |
| `\mathrm{GeV^{3}}` | 2 | 2 |
| `\mathrm{Hz}` | 2 | 1 |
| `\mathrm{Pa}` | 2 | 2 |
| `\mathrm{TeV^{-2}}` | 2 | 2 |
| `\mathrm{eV^{2}}` | 2 | 1 |
| `\mathrm{kg^2}` | 2 | 1 |
| `\mathrm{kg^{2}}` | 2 | 1 |
| `\mathrm{m^{3}s^{-1}}` | 2 | 2 |
| `\mathrm{AU}` | 1 | 1 |
| `\mathrm{A\,m^{-2}}` | 1 | 1 |
| `\mathrm{C\,m^{-3}}` | 1 | 1 |
| `\mathrm{GHz}` | 1 | 1 |
| `\mathrm{MHz}` | 1 | 1 |
| `\mathrm{TeV^{2}}` | 1 | 1 |
| `\mathrm{Wb}` | 1 | 1 |
| `\mathrm{\mu m}` | 1 | 1 |
| `\mathrm{kg\,m\,s^{-1}}` | 1 | 1 |
| `\mathrm{mm}` | 1 | 1 |
| `\mathrm{mm\,s^{-1}}` | 1 | 1 |
| **TOTAL (`\mathrm`)** | **359** | **41 of 49** |

Two units sit outside `\mathrm` but inside math: `\text{kg}` at the-landau-pole-triviality-and-vacuum-stability.md:14 and `\text{m}` at the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.md:184. With them the unit total is **361** in **41** files.

## 2. Collisions table

77 occurrences in 20 rows: symbols that share a spelling with a unit but are subscripts or operators. A subscript never carries a unit.

| file:line | token | what it actually is |
|---|---|---|
| the-equation-of-state-and-the-barotropic-condition.md:46, 54, 158 | `\mathrm{d}` | differential $\mathrm{d}$ ($\mathrm{d}^4x$, $\mathrm{d}p$, $\mathrm{d}x$) |
| the-equation-of-state-and-the-barotropic-condition.md:73, 151 | `\mathrm{mol}` | molar-mass subscript $\mu_{\mathrm{mol}}$ |
| the-equation-of-state-and-the-barotropic-condition.md:27, 64, 66, 73, 148 | `\mathrm{s}` | sound speed / symmetric part / unitary-matrix label |
| the-fluid-wave-correspondence-which-constant-each-field-carries.md:41, 46 | `\mathrm{D}` | material / covariant derivative $\mathrm{D}$ |
| the-fluid-wave-correspondence-which-constant-each-field-carries.md:27, 120 | `\mathrm{d}` | differential $\mathrm{d}$ ($\mathrm{d}^4x$, $\mathrm{d}p$, $\mathrm{d}x$) |
| the-fluid-wave-correspondence-which-constant-each-field-carries.md:178 | `\mathrm{s}` | sound speed / symmetric part / unitary-matrix label |
| the-force-content-of-the-primordial-model-one-connection-a-nine-dimensional-kernel-and-rank-five.md:95 | `\mathrm{S}` | symmetric group $\mathrm{S}(\mathrm{U}(2)\times\mathrm{U}(2))$ |
| the-four-products-composition-probability-causality-and-the-indefinite-form.md:117, 124, 403 | `\mathrm{a}` | antisymmetric part $f_{\mathrm{a}}$ |
| the-four-products-composition-probability-causality-and-the-indefinite-form.md:116, 123, 403 | `\mathrm{s}` | sound speed / symmetric part / unitary-matrix label |
| the-h-norm-amplitude-and-frame.md:240 | `\mathrm{s}` | sound speed / symmetric part / unitary-matrix label |
| the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md:22, 199 | `\mathrm{d}` | differential $\mathrm{d}$ ($\mathrm{d}^4x$, $\mathrm{d}p$, $\mathrm{d}x$) |
| the-lagrangian-and-the-higgs-field.md:18, 44, 45, 53, 70, 178 | `\mathrm{d}` | differential $\mathrm{d}$ ($\mathrm{d}^4x$, $\mathrm{d}p$, $\mathrm{d}x$) |
| the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.md:741, 744 | `\mathrm{msl}` | Maslov phase $\theta_{\mathrm{msl}}$ |
| the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.md:591, 597, 609, 881 | `\mathrm{ps}` | phase-space action label $S_{\mathrm{ps}}$ |
| the-one-dimensional-reverse-map-characteristics-kdv-hopf.md:48 | `\mathrm{d}` | differential $\mathrm{d}$ ($\mathrm{d}^4x$, $\mathrm{d}p$, $\mathrm{d}x$) |
| the-one-dimensional-reverse-map-characteristics-kdv-hopf.md:40, 43, 148, 158, 175, 176 | `\mathrm{s}` | sound speed / symmetric part / unitary-matrix label |
| the-one-loop-coefficient-of-the-case-with-no-force.md:91 | `\mathrm{P}` | Planck-scale subscript $M_{\mathrm{P}}$ |
| the-osterwalder-schrader-axioms-in-biquaternionic-form.md:10, 60, 63, 87, 89, 97, 102, 112, 149, 188, 201, 204 | `\mathrm{J}` | reflection operator $\mathrm{J}_{\mathrm{rfl}}$ / Jordan label |
| the-partition-two-invariants-and-four-regimes.md:701 | `\mathrm{J}` | reflection operator $\mathrm{J}_{\mathrm{rfl}}$ / Jordan label |
| the-partition-two-invariants-and-four-regimes.md:701 | `\mathrm{s}` | sound speed / symmetric part / unitary-matrix label |

## 3. Per-file table

`units` = real units inside `\mathrm{}` (token@line). `outside` = bare units after a math span, hybrid units, and units in `\text{}`.

| article | units | tokens @ lines | outside | lines |
|---|---:|---|---:|---|
| the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.md | 28 | Wb@112; m^{-3}@124; s^{-1}@124; m@125; m\,s^{-1}@234; m\,s^{-1}@235; m^{-3}@275; s^{-1}@275; eV@276; s^{-1}@277; m^{-3}@279; Hz@281; Hz@282; K@285; m^{-3}@286; m@286; m^{-3}@315; C\,m^{-3}@315; mm\,s^{-1}@316; A\,m^{-2}@316; m\,s^{-1}@319; s^{-1}@320; s^{-1}@321; eV@321; m@322; m@323; K@323; m^{-3}@323 | 0 | — |
| the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.md | 37 | K@103; s@103; J\,m^{-3}K^{-4}@115; K (unbraced)@129; m^{-3}@129; K@137; K@137; J@138; K@140; m^{-3}@144; J\,m^{-3}@145; eV\,cm^{-3}@145; Pa@146; J\,m^{-3}K^{-1}@147; m^{-3}@147; kg\,m^{-3}@148; kg@151; MeV@188; K@189; K@190; keV@205; MeV@236; m^{-3}@237; m^{3}s^{-1}@238; s^{-1}@239; s^{-1}@239; J\,m^{-3}K^{-4}@313; K (unbraced)@315; m^{-3}@315; K@316; m^{-3}@316; J\,m^{-3}@316; kg\,m^{-3}@317; MeV@321; K@321; K@321; keV@322 | 0 | — |
| the-equation-of-state-and-the-barotropic-condition.md | 0 | — | 0 | — |
| the-excitation-ladder-theory-of-flavour.md | 7 | kg@113; kg@113; kg@113; MeV@113; kg@113; TeV@162; TeV@237 | 13 | K@160; K@160; K@180; K@181; K@182; K@183; K@184; K@185; K@186; K@187; K@193; K@254; K@255 |
| the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.md | 1 | GeV@130 | 0 | — |
| the-fluid-wave-correspondence-which-constant-each-field-carries.md | 0 | — | 0 | — |
| the-force-content-of-the-primordial-model-one-connection-a-nine-dimensional-kernel-and-rank-five.md | 3 | MeV@169; MeV@276; TeV^{-2}@277 | 1 | MeV@290 |
| the-four-products-composition-probability-causality-and-the-indefinite-form.md | 0 | — | 0 | — |
| the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md | 1 | mm@22 | 26 | nm@33; m@33; mm@33; nm@45; mm@56; m@56; eV@57; nm@57; m@57; nm@58; nm@74; m@74; mm@74; m@74; mm@74; m@117; mm@117; mm@121; cm@137; mm@137; m@137; mm@163; m@163; m@175; m@176; mm@197 |
| the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.md | 7 | MeV@212; MeV@212; GeV^{3}@215; GeV^{2}@216; eV@217; s@219; s@222 | 4 | eV@353; s@353; eV@373; MeV@390 |
| the-gauge-identity-the-anomaly-and-the-axioms-of-qcd.md | 10 | MeV@182; MeV@183; MeV@183; MeV@184; cm@204; cm@205; MeV@258; MeV@259; cm@261; cm@262 | 0 | — |
| the-gauge-loop-is-absent-not-small.md | 2 | GeV@268; GeV@281 | 0 | — |
| the-generating-functional-of-the-standard-model-sources-fixing-the-ghosts-and-the-angle.md | 2 | GeV@23; GeV@157 | 0 | — |
| the-glauber-gluon-the-mode-the-corner-keeps-and-the-coulomb-one-it-drops.md | 2 | GeV^{2}@92; GeV^{2}@93 | 2 | fm@92; GeV@93 |
| the-h-norm-amplitude-and-frame.md | 0 | — | 0 | — |
| the-hierarchy-problem-and-naturalness.md | 0 | — | 0 | — |
| the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.md | 1 | eV@184 | 1 | m@184 |
| the-hyperfine-splitting-as-a-corner-only-number-113-mev-and-the-scaling-that-fails.md | 2 | GeV@58; GeV^{3}@82 | 30 | MeV@1; MeV@8; MeV@16; MeV@16; MeV@20; GeV@21; GeV@32; MeV@33; MeV@33; GeV@48; GeV@48; MeV@58; GeV@62; GeV@63; GeV@65; GeV@82; GeV@82; MeV@101; MeV@110; MeV@110; MeV@133; MeV@133; GeV@134; GeV@135; MeV@141; GeV@143; MeV@143; GeV@143; MeV@156; GeV@157 |
| the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md | 3 | eV@57; eV@57; GeV@67 | 0 | — |
| the-lagrangian-and-the-higgs-field.md | 11 | J\,m^{-3}@18; GeV^{4}@18; kg@31; kg@133; GeV@133; kg@133; kg@133; J\,m^{-3}@137; GeV^{4}@137; kg@189; GeV^{4}@196 | 0 | — |
| the-lagrangian-and-the-nonlinear-sigma-model.md | 2 | MeV@110; MeV@235 | 0 | — |
| the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling.md | 14 | kg@109; kg@109; MeV@109; kg@109; TeV@123; TeV^{2}@130; TeV@130; TeV@147; TeV@159; TeV@159; TeV@159; TeV@159; TeV@170; TeV@171 | 0 | — |
| the-lagrangian-and-the-w-and-z-bosons.md | 2 | GeV@53; GeV@239 | 0 | — |
| the-lagrangian-and-the-weak-force.md | 5 | GeV@50; TeV^{-2}@50; MeV@120; eV@122; GeV^{-2}@192 | 2 | s@122; s@122 |
| the-lamb-log-the-scaling-z-alpha-to-the-fifth-and-the-beta-inherited-unchanged.md | 4 | MeV@190; eV@190; MHz@204; GHz@204 | 15 | MeV@36; eV@37; GHz@38; MHz@38; MHz@93; GHz@93; MHz@116; GHz@129; GHz@129; eV@190; GHz@201; eV@203; MHz@213; GHz@219; GHz@227 |
| the-landau-pole-triviality-and-vacuum-stability.md | 53 | TeV@13; TeV@24; TeV@32; GeV@80; TeV@80; TeV@86; TeV@87; GeV@97; TeV@98; TeV@99; TeV@100; TeV@101; TeV@110; TeV@157; TeV@172; TeV@173; TeV@174; TeV@175; TeV@178; TeV@193; TeV@194; TeV@195; TeV@200; TeV@200; TeV@204; TeV@230; kg@288; kg@290; kg@298; kg@298; TeV@303; TeV@305; TeV@305; kg@319; MeV@320; TeV@321; TeV@322; TeV@352; TeV@354; TeV@357; TeV@367; GeV@367; GeV@367; TeV@374; TeV@376; TeV@381; TeV@389; TeV@395; TeV@397; TeV@397; TeV@401; eV@420; TeV@423 | 42 | kg@25; kg@33; kg@33; kg@35; kg@178; kg@178; kg@182; kg@225; kg@227; kg@227; kg@273; kg@273; kg@273; kg@277; kg@281; kg@282; kg@283; kg@293; kg@293; kg@295; kg@295; kg@301; kg@301; kg@301; kg@303; kg@377; kg@383; kg@383; kg@384; kg@385; kg@385; kg@397; kg@397; kg@397; kg@397; kg@405; kg@405; kg@405; kg@421; kg@422; GeV$^{-4}$@268; kg@14 |
| the-ledger-of-two-collapses-in-a-non-abelian-theory-terms-that-survive-and-charges-that-precess.md | 1 | GeV@33 | 4 | GeV@73; GeV@74; GeV@146; GeV$^2$@73 |
| the-local-thermal-structure-kb-as-the-scale-of-imaginary-time.md | 3 | K@44; K@76; K@76 | 0 | — |
| the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.md | 19 | TeV@156; TeV@166; kg@166; m^{-1}@179; m@182; kg@195; kg@197; TeV@215; TeV@216; kg@216; kg@217; kg@217; kg@217; kg@217; m^{-1}@218; m@218; kg@227; TeV@227; m@227 | 0 | — |
| the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill.md | 1 | m@103 | 0 | — |
| the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model.md | 1 | GeV@119 | 0 | — |
| the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner.md | 3 | eV@22; GeV@63; MeV@63 | 21 | eV@12; eV@31; GeV@31; MeV@31; eV@44; MeV@48; MeV@49; MeV@50; GeV@51; GeV@52; MeV@53; MeV@54; GeV@55; GeV@56; GeV@122; eV@122; eV@135; eV@176; eV@176; eV@193; eV@215 |
| the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.md | 1 | kg@788 | 0 | — |
| the-non-quantum-limit-of-the-biquaternion-model.md | 13 | m^{-1}@36; m@49; m@58; m@58; m^{-1}@238; m@238; m@238; m^{-1}@238; m@242; m@243; \mu m@244; AU@248; kg\,m\,s^{-1}@248 | 0 | — |
| the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form.md | 4 | keV@161; eV@163; eV@163; eV@163 | 0 | — |
| the-nonlinear-sigma-model-in-biquaternionic-form.md | 2 | GeV@60; GeV@60 | 0 | — |
| the-octet-is-repulsive-plus-one-sixth-against-minus-four-thirds.md | 4 | GeV^{-1}@57; GeV^{-1}@57; GeV^{-1}@135; GeV^{-1}@163 | 3 | GeV@57; GeV@57; GeV@162 |
| the-one-coupling-that-returns-the-standard-model.md | 1 | GeV@142 | 13 | TeV@104; TeV@104; TeV@121; TeV@122; TeV@123; TeV@125; TeV@135; TeV@136; GeV@148; GeV@148; TeV@237; TeV@238; TeV@250 |
| the-one-dimensional-reverse-map-characteristics-kdv-hopf.md | 0 | — | 0 | — |
| the-one-error-bar-the-phase-cannot-own.md | 18 | GeV@28; GeV@29; TeV@133; GeV@139; GeV@140; GeV@141; TeV@142; GeV@145; GeV@172; GeV@172; GeV@183; GeV@184; GeV@185; GeV@186; TeV@271; GeV@307; GeV@308; GeV@309 | 0 | — |
| the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient.md | 9 | MeV@86; GeV@87; TeV@87; GeV@241; GeV@242; MeV@249; GeV@257; GeV@277; GeV@278 | 0 | — |
| the-one-loop-coefficient-of-the-case-with-no-force.md | 1 | GeV@51 | 1 | GeV@143 |
| the-osterwalder-schrader-axioms-in-biquaternionic-form.md | 0 | — | 0 | — |
| the-ozi-rule-a-theorem-at-n-equals-infinity-and-a-rule-at-n-equals-three.md | 2 | GeV^{-2}@130; GeV^{2}@131 | 1 | GeV@130 |
| the-partition-two-invariants-and-four-regimes.md | 0 | — | 0 | — |
| the-parton-model-and-deep-inelastic-scattering.md | 17 | GeV@62; GeV@62; GeV^{2}@62; GeV@62; GeV^{2}@62; GeV^{2}@104; GeV^{2}@180; eV^{2}@198; eV^{2}@230; GeV^{2}@294; GeV^{2}@294; GeV^{2}@317; J@317; J@317; J@317; GeV^{2}@333; GeV^{2}@395 | 0 | — |
| the-phase-has-a-screening-length-after-all.md | 8 | m@24; TeV@27; TeV@97; m@98; m@103; m@152; m@297; m@320 | 0 | — |
| the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.md | 42 | J\,m^{-3}K^{-4}@67; K (unbraced)@84; m^{-3}@84; K@97; K@97; J@97; K@100; m^{-3}@104; J\,m^{-3}@105; eV\,cm^{-3}@106; Pa@107; kg\,m^{-3}@108; J\,m^{-3}K^{-1}@109; eV\,cm^{-3}@112; MeV@204; K@205; MeV@206; K@206; m^{3}s^{-1}@221; m@222; MeV@222; m^{-3}@223; s^{-1}@223; s^{-1}@224; keV@226; MeV@273; keV@275; keV@275; J\,m^{-3}K^{-4}@305; K (unbraced)@306; m^{-3}@306; K@307; m^{-3}@307; J\,m^{-3}@308; eV\,cm^{-3}@308; kg\,m^{-3}@309; J\,m^{-3}K^{-1}@310; m^{-3}@310; MeV@315; K@315; K@315; keV@316 | 0 | — |
| the-pmns-matrix-and-lepton-mixing.md | 12 | kg^2@112; kg^2@113; kg^{2}@132; m@132; GeV@132; MeV@139; GeV@140; MeV@141; MeV@142; GeV@144; kg^{2}@144; GeV@146 | 35 | m@139; m@139; m@140; m@140; m@141; m@141; m@142; m@142; m@144; m@144; m@146; kg@229; kg@229; kg@229; kg@229; kg@230; kg@230; kg@230; kg@230; kg@238; kg@238; kg@239; kg@240; kg@260; kg@260; kg@260; kg@260; kg@332; kg@332; kg@332; kg@332; kg@349; kg@350; kg$^2$@349; kg$^2$@350 |

No unit of any kind (8): the-equation-of-state-and-the-barotropic-condition.md, the-fluid-wave-correspondence-which-constant-each-field-carries.md, the-four-products-composition-probability-causality-and-the-indefinite-form.md, the-h-norm-amplitude-and-frame.md, the-hierarchy-problem-and-naturalness.md, the-one-dimensional-reverse-map-characteristics-kdv-hopf.md, the-osterwalder-schrader-axioms-in-biquaternionic-form.md, the-partition-two-invariants-and-four-regimes.md.

## 4. The two numbers

**41 of the 49 articles carry at least one real unit.**

**361 real-unit occurrences** — 359 in `\mathrm` (355 braced + 4 unbraced `\mathrm K`) and 2 in `\text` (`\text{kg}`, `\text{m}`). The `\mathrm{...}`-only count is 359.

## 5. Units outside `\mathrm` (separate sweep)

### 5.1 Unit symbol after a math span (208 occurrences, 16 files)

| token | occurrences | files |
|---|---:|---:|
| `kg` | 62 | 2 |
| `GeV` | 31 | 8 |
| `MeV` | 25 | 5 |
| `m` | 21 | 2 |
| `eV` | 15 | 4 |
| `K` | 13 | 1 |
| `TeV` | 11 | 1 |
| `mm` | 9 | 1 |
| `GHz` | 7 | 1 |
| `nm` | 5 | 1 |
| `MHz` | 4 | 1 |
| `s` | 3 | 2 |
| `cm` | 1 | 1 |
| `fm` | 1 | 1 |

`rad` (radian) was excluded: it is an angle, not a dimensional unit. Six occurrences: the-the-pmns-matrix-and-lepton-mixing.md:139, 140, 141, 142, 345 and the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md:76.

### 5.2 Hybrid: unit symbol outside math carrying a math superscript (4 occurrences, 3 files)

| file:line | form |
|---|---|
| the-landau-pole-triviality-and-vacuum-stability.md:268 | `GeV$^{-4}$` |
| the-ledger-of-two-collapses-in-a-non-abelian-theory-terms-that-survive-and-charges-that-precess.md:73 | `GeV$^2$` |
| the-pmns-matrix-and-lepton-mixing.md:349 | `kg$^2$` |
| the-pmns-matrix-and-lepton-mixing.md:350 | `kg$^2$` |

### 5.3 Unit words in prose (13 occurrences, 7 files)

| file:line | word | context |
|---|---|---|
| the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.md:150 | metre | a cubic metre |
| the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md:45 | metre | a one-metre apparatus |
| the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md:56 | millimetre | half a millimetre |
| the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md:57 | millimetres | from millimetres to nanometres |
| the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md:57 | nanometres | from millimetres to nanometres |
| the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md:176 | millimetre | millimetre pixels |
| the-lagrangian-and-the-higgs-field.md:18 | kilograms | quoted in kilograms |
| the-landau-pole-triviality-and-vacuum-stability.md:18 | kilograms | written in kilograms |
| the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner.md:198 | electronvolt | One electronvolt gives |
| the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.md:57 | seconds | the time in seconds |
| the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.md:482 | seconds | the time in seconds |
| the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.md:111 | metre | per cubic metre |
| the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.md:112 | kilograms | rather than in kilograms |

### 5.4 Unit symbols in prose (3 occurrences)

| file:line | token | context |
|---|---|---|
| the-landau-pole-triviality-and-vacuum-stability.md:18 | `GeV` | "are written in GeV" |
| the-landau-pole-triviality-and-vacuum-stability.md:18 | `GeV` | "the corpus quotes energies in GeV" |
| the-landau-pole-triviality-and-vacuum-stability.md:18 | `GeV` | "a GeV value is an energy" |

### 5.5 Headings, table headers and captions naming a unit (8)

| file:line | kind | what |
|---|---|---|
| the-hyperfine-splitting-as-a-corner-only-number-113-mev-and-the-scaling-that-fails.md:1 | section title | $113$ MeV in the title |
| the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.md:279 | table header | column head $n$ ($\mathrm{m^{-3}}$) |
| the-landau-pole-triviality-and-vacuum-stability.md:170 | table header | column head (kg) |
| the-landau-pole-triviality-and-vacuum-stability.md:268 | table row label | "(the age, in GeV$^{-4}$)" |
| the-non-quantum-limit-of-the-biquaternion-model.md:36 | table header | column head $\nu_m$ ($\mathrm{m^{-1}}$) |
| the-non-quantum-limit-of-the-biquaternion-model.md:49 | table header row | cell $L=1\times10^{-9}\ \mathrm{m}$ |
| the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form.md:163 | table header | three column heads (eV) |
| the-parton-model-and-deep-inelastic-scattering.md:294 | table header | two cells "$2\to20\ \mathrm{GeV^{2}}$" |

## 6. Commands

### 6.1 Shell

```bash
cd /home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit
wc -l /tmp/slice3.txt                      # 49 paths, one per line, no extension
grep -c '\mathrm' articles_physics/<file>.md   # 2182 total: 2044 braced, 138 unbraced
grep -nE '\mathrm\{[^}]*\}' articles_physics/<file>.md   # first pass, per file
grep -nE '^#' articles_physics/<file>.md | grep -E 'GeV|TeV|MeV|keV|eV|kg|cm|mm|nm|fm|Hz|Pa'
grep -nE 'kilogram|metre|meter|millimetre|nanometre|electronvolt|second' articles_physics/<file>.md
python3 - <<'EOF' ... EOF      # header-row scan: '|' row whose next line is |---|, matched against
                               # \(kg\)|(GeV)|... and \(\mathrm{...}\) cells
md5sum articles_physics/<file>.md   # compared against §6.3
```
### 6.2 The measuring script (all counts in parts 1–5)

```python
import re,hashlib,os,time
from collections import Counter,defaultdict
from datetime import datetime

files=['articles_physics/'+l.strip()+'.md' for l in open('/tmp/slice3.txt') if l.strip()]
START=datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def spans(s):
    out=[];i=0
    while i<len(s):
        j=s.find('$',i)
        if j<0:break
        if s.startswith('$$',j):
            k=s.find('$$',j+2)
            if k<0:break
            out.append((j+2,k));i=k+2
        else:
            k=s.find('$',j+1)
            if k<0:break
            out.append((j+1,k));i=k+1
    return out

def mblocks(s):
    out=[];i=0
    while True:
        j=s.find('\\mathrm',i)
        if j<0:break
        k=j+7
        if k<len(s) and s[k]=='{':
            d=0;l=k
            while l<len(s):
                if s[l]=='{':d+=1
                elif s[l]=='}':
                    d-=1
                    if d==0:break
                l+=1
            content=s[k+1:l]; end=l+1
            m=re.match(r'\^\{([^{}]*)\}|\^(\w)',s[end:])
            fold=''
            if m: fold='^{'+ (m.group(1) if m.group(1) is not None else m.group(2)) +'}'
            out.append((j,content,content+fold)); i=end
        else:
            kk=k
            while kk<len(s) and s[kk] in ' \t': kk+=1
            out.append((j,'<UNBRACED>'+s[kk:kk+1],'<UNBRACED>'+s[kk:kk+1])); i=j+9
    return out

PURE={'TeV','GeV','MeV','keV','eV','kg','cm','mm','nm','fm','Hz','GHz','MHz','Pa','Wb','AU','\\mu m',
'm^{-3}','s^{-1}','m^{-1}','GeV^{2}','GeV^{4}','GeV^{-2}','m^{3}s^{-1}','kg^2','kg^{2}',
'J\\,m^{-3}','J\\,m^{-3}K^{-4}','J\\,m^{-3}K^{-1}','eV\\,cm^{-3}','kg\\,m^{-3}','m\\,s^{-1}',
'C\\,m^{-3}','mm\\,s^{-1}','A\\,m^{-2}','kg\\,m\\,s^{-1}','eV\\,m','C\\,m','V/m','eV/T','MeV\\,fm','TeV\\,m'}
SPECIAL={('the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.md',138,'J'),
 ('the-parton-model-and-deep-inelastic-scattering.md',317,'J'),
 ('the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.md',97,'J'),
 ('the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.md',103,'s'),
 ('the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.md',219,'s'),
 ('the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.md',222,'s')}

real=0; non=0; nonuni=0; unbraced=0; unbracedK=0
filesA=set(); per=defaultdict(list); tottok=Counter(); tokfiles=defaultdict(set)
collmap=defaultdict(list)
COLLSET={'m','s','K','J','C','N','W','T','V','A','g','d','D','S','a','P','mol','ps','msl'}
for f in files:
    b=f.split('/')[-1]
    for ln,line in enumerate(open(f),1):
        for pos,c,disp in mblocks(line):
            if c.startswith('<UNBRACED>'):
                unbraced+=1
                if c=='<UNBRACED>K':
                    unbracedK+=1; real+=1; filesA.add(f)
                    per[f].append((ln,'K (unbraced)')); tottok['K (unbraced)']+=1; tokfiles['K (unbraced)'].add(f)
                continue
            unit=(c in PURE) or c in ('m','K') or ((b,ln,c) in SPECIAL)
            if unit:
                real+=1; filesA.add(f)
                per[f].append((ln,disp)); tottok[disp]+=1; tokfiles[disp].add(f)
            else:
                non+=1
                if c in COLLSET: nonuni+=1; collmap[(b,c)].append(ln)

UNIT=r'(?:TeV|GeV|MeV|keV|eV|MHz|GHz|kHz|Hz|kPa|MPa|GPa|Pa|kJ|MJ|kW|MW|kV|MV|mA|kg|mg|cm|mm|nm|pm|fm|km|ms|ns|ps|fs|nb|mol|sr|kpc|Mpc|Gyr|yr|Wb|m|s|g|K|J|C|N|W|T|V|A)'
tail=re.compile(r'^\s*('+UNIT+r')(?![A-Za-z0-9])')
perB=defaultdict(list); totB=Counter(); filesB=set()
for f in files:
    for ln,line in enumerate(open(f),1):
        for a,b in spans(line):
            body=line[a:b]
            if not re.search(r'\d',body): continue
            if not re.search(r'[\d}]$',body.rstrip()): continue
            m=tail.match(line[b+1:b+10])
            if m: perB[f].append((ln,m.group(1))); totB[m.group(1)]+=1; filesB.add(f)

patC=re.compile(r'(?<![A-Za-z\\])([A-Za-z]{1,4})\$\^\{([^{}]*)\}\$|(?<![A-Za-z\\])([A-Za-z]{1,4})\$\^([-−]?\d)\$')
UNITS_C={'m','s','kg','g','cm','mm','nm','fm','km','K','J','C','N','W','T','V','A','Hz','Pa','GeV','TeV','MeV','keV','eV','Wb','mol','sr','nb'}
perC=defaultdict(list); filesC=set()
for f in files:
    for ln,line in enumerate(open(f),1):
        for m in patC.finditer(line):
            w=m.group(1) or m.group(3)
            if w in UNITS_C: perC[f].append((ln,m.group(0))); filesC.add(f)

TXT=re.compile(r'\\(?:text|textrm|mbox)\{([^{}]*)\}')
perT=defaultdict(list)
for f in files:
    for ln,line in enumerate(open(f),1):
        for m in TXT.finditer(line):
            if m.group(1) in ('kg','m','s','K','J','eV','GeV','MeV','TeV','cm','mm','Hz'):
                perT[f].append((ln,m.group(1)))

Tfiles=[f for f in perT if perT[f]]

D=[('the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.md',150,'metre','a cubic metre'),
   ('the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md',45,'metre','a one-metre apparatus'),
   ('the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md',56,'millimetre','half a millimetre'),
   ('the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md',57,'millimetres','from millimetres to nanometres'),
   ('the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md',57,'nanometres','from millimetres to nanometres'),
   ('the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md',176,'millimetre','millimetre pixels'),
   ('the-lagrangian-and-the-higgs-field.md',18,'kilograms','quoted in kilograms'),
   ('the-landau-pole-triviality-and-vacuum-stability.md',18,'kilograms','written in kilograms'),
   ('the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner.md',198,'electronvolt','One electronvolt gives'),
   ('the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.md',57,'seconds','the time in seconds'),
   ('the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.md',482,'seconds','the time in seconds'),
   ('the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.md',111,'metre','per cubic metre'),
   ('the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.md',112,'kilograms','rather than in kilograms')]
for b,ln,w,why in D:
    assert w.lower() in open('articles_physics/'+b).read().split('\n')[ln-1].lower(), (b,ln,w)

PROSE=[('the-landau-pole-triviality-and-vacuum-stability.md',18,'GeV','"are written in GeV"'),
       ('the-landau-pole-triviality-and-vacuum-stability.md',18,'GeV','"the corpus quotes energies in GeV"'),
       ('the-landau-pole-triviality-and-vacuum-stability.md',18,'GeV','"a GeV value is an energy"')]
for b,ln,w,why in PROSE:
    assert w in open('articles_physics/'+b).read().split('\n')[ln-1], (b,ln,w)

HEAD=[('the-hyperfine-splitting-as-a-corner-only-number-113-mev-and-the-scaling-that-fails.md',1,'section title','$113$ MeV in the title','MeV'),
      ('the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.md',279,'table header','column head $n$ ($\\mathrm{m^{-3}}$)','m^{-3}'),
      ('the-landau-pole-triviality-and-vacuum-stability.md',170,'table header','column head (kg)','(kg)'),
      ('the-landau-pole-triviality-and-vacuum-stability.md',268,'table row label','"(the age, in GeV$^{-4}$)"','GeV$^{-4}$'),
      ('the-non-quantum-limit-of-the-biquaternion-model.md',36,'table header','column head $\\nu_m$ ($\\mathrm{m^{-1}}$)','m^{-1}'),
      ('the-non-quantum-limit-of-the-biquaternion-model.md',49,'table header row','cell $L=1\\times10^{-9}\\ \\mathrm{m}$','mathrm{m}'),
      ('the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form.md',163,'table header','three column heads (eV)','mathrm{eV}'),
      ('the-parton-model-and-deep-inelastic-scattering.md',294,'table header','two cells "$2\\to20\\ \\mathrm{GeV^{2}}$"','GeV')]
for b,ln,k,why,must in HEAD:
    line=open('articles_physics/'+b).read().split('\n')[ln-1]
    assert must in line, (b,ln,must)

md5=[]
for f in files:
    md5.append(hashlib.md5(open(f,'rb').read()).hexdigest()+'  '+f.split('/')[-1])
END=datetime.now().strftime('%Y-%m-%d %H:%M:%S')

L=[]; W=L.append
W('# Dimensional sweep — slice 3 (token inventory)\n')
W('Read-only inventory of the 49 articles of sweep slice 3. No article was edited, no file created or removed except this report.\n')
W('**Snapshot.** Measured %s–%s local time against the working tree as it stood then; md5 of all 49 files is in §6.3. One file, *the-hierarchy-problem-and-naturalness.md*, was edited by another process at 21:16:35 during this audit and now declares the Original Planck Units; it is counted in its post-edit state, in which it holds no unit at all. The earlier draft of this report (415 units in 42 files) was taken before that edit and is superseded by the numbers below.\n'%(START,END))
W('**Counting rule (same as slices 1–2).** One occurrence = one `\\mathrm{...}` token in math. An exponent written after the closing brace is folded into the token (`\\mathrm{GeV}^2` → `GeV^{2}`); an exponent written inside the brace gives the same token, so both spellings aggregate. A composite such as `\\mathrm{J\\,m^{-3}K^{-4}}` counts once. A `\\mathrm{...}` whose content is a *label* is not a unit and is not counted in parts 1, 3 or 4.\n')
W('**Base.** The 49 files hold **%d** `\\mathrm` occurrences: **%d** braced and **%d** unbraced (`\\mathrm d`, `\\mathrm K`, …). Of these, **%d** are real units inside `\\mathrm{}` (part 1), **%d** are unit-lookalike symbols (part 2), and **%d** are ordinary labels and words. Two further real units sit in `\\text{...}`.\n'%(unbraced+non+real-unbracedK, non+real-unbracedK, unbraced, real-unbracedK, nonuni, non-nonuni))
W('**Totals.** `\\mathrm`-borne real units: **%d** occurrences in **%d** files (%d braced + %d unbraced `\\mathrm K`), plus %d in `\\text{}`. Units written outside math: **%d** bare (part 5.1) and **%d** hybrid (part 5.2). Articles carrying no unit of any kind: %d (part 3).\n'%(
  real,len(filesA),real-unbracedK,unbracedK,sum(len(v) for v in perT.values()),sum(totB.values()),sum(len(v) for v in perC.values()),
  len([1 for f in files if not per[f] and not perB[f] and not perC[f] and not perT[f]])))
W('## 1. Totals table\n')
W('| token | occurrences | files |')
W('|---|---:|---:|')
for k,v in sorted(tottok.items(), key=lambda kv:(-kv[1],kv[0])):
    lab='`\\mathrm K` (unbraced)' if k=='K (unbraced)' else '`\\mathrm{%s}`'%k
    W('| %s | %d | %d |'%(lab,v,len(tokfiles[k])))
W('| **TOTAL (`\\mathrm`)** | **%d** | **%d of 49** |'%(real,len(filesA)))
W('')
W('Two units sit outside `\\mathrm` but inside math: `\\text{kg}` at the-landau-pole-triviality-and-vacuum-stability.md:14 and `\\text{m}` at the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.md:184. With them the unit total is **%d** in **%d** files.\n'%(real+sum(len(v) for v in perT.values()), len(filesA|set(Tfiles))))
W('## 2. Collisions table\n')
W('%d occurrences in %d rows: symbols that share a spelling with a unit but are subscripts or operators. A subscript never carries a unit.\n'%(nonuni,len(collmap)))
W('| file:line | token | what it actually is |')
W('|---|---|---|')
MEAN={'s':'sound speed / symmetric part / unitary-matrix label','J':'reflection operator $\\mathrm{J}_{\\mathrm{rfl}}$ / Jordan label','mol':'molar-mass subscript $\\mu_{\\mathrm{mol}}$','d':'differential $\\mathrm{d}$ ($\\mathrm{d}^4x$, $\\mathrm{d}p$, $\\mathrm{d}x$)','D':'material / covariant derivative $\\mathrm{D}$','a':'antisymmetric part $f_{\\mathrm{a}}$','S':'symmetric group $\\mathrm{S}(\\mathrm{U}(2)\\times\\mathrm{U}(2))$','P':'Planck-scale subscript $M_{\\mathrm{P}}$','ps':'phase-space action label $S_{\\mathrm{ps}}$','msl':'Maslov phase $\\theta_{\\mathrm{msl}}$'}
for (b,c),d in sorted(collmap.items()):
    W('| %s:%s | `\\mathrm{%s}` | %s |'%(b,', '.join(map(str,sorted(set(d)))),c,MEAN.get(c,'label')))
W('')
W('## 3. Per-file table\n')
W('`units` = real units inside `\\mathrm{}` (token@line). `outside` = bare units after a math span, hybrid units, and units in `\\text{}`.\n')
W('| article | units | tokens @ lines | outside | lines |')
W('|---|---:|---|---:|---|')
for f in files:
    b=f.split('/')[-1]
    toks='; '.join('%s@%d'%(t,l) for l,t in per[f]) if per[f] else '—'
    out=perB[f]+perC[f]+perT[f]
    outl='; '.join('%s@%d'%(t,l) for l,t in out) if out else '—'
    W('| %s | %d | %s | %d | %s |'%(b,len(per[f]),toks,len(out),outl))
W('')
clean=[f.split('/')[-1] for f in files if not per[f] and not perB[f] and not perC[f] and not perT[f]]
W('No unit of any kind (%d): %s.\n'%(len(clean),', '.join(clean)))
W('## 4. The two numbers\n')
W('**%d of the 49 articles carry at least one real unit.**\n'%len(filesA|set(Tfiles)))
W('**%d real-unit occurrences** — %d in `\\mathrm` (%d braced + %d unbraced `\\mathrm K`) and %d in `\\text` (`\\text{kg}`, `\\text{m}`). The `\\mathrm{...}`-only count is %d.\n'%(
  real+sum(len(v) for v in perT.values()),real,real-unbracedK,unbracedK,sum(len(v) for v in perT.values()),real))
W('## 5. Units outside `\\mathrm` (separate sweep)\n')
W('### 5.1 Unit symbol after a math span (%d occurrences, %d files)\n'%(sum(totB.values()),len(filesB)))
W('| token | occurrences | files |')
W('|---|---:|---:|')
for k,v in sorted(totB.items(), key=lambda kv:(-kv[1],kv[0])):
    W('| `%s` | %d | %d |'%(k,v,len({f for f in filesB if any(t==k for _,t in perB[f])})))
W('')
W('`rad` (radian) was excluded: it is an angle, not a dimensional unit. Six occurrences: the-the-pmns-matrix-and-lepton-mixing.md:139, 140, 141, 142, 345 and the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md:76.\n')
W('### 5.2 Hybrid: unit symbol outside math carrying a math superscript (%d occurrences, %d files)\n'%(sum(len(v) for v in perC.values()),len(filesC)))
W('| file:line | form |')
W('|---|---|')
for f in files:
    for ln,t in perC[f]: W('| %s:%d | `%s` |'%(f.split('/')[-1],ln,t))
W('')
W('### 5.3 Unit words in prose (%d occurrences, %d files)\n'%(len(D),len({d[0] for d in D})))
W('| file:line | word | context |')
W('|---|---|---|')
for b,ln,w,why in D: W('| %s:%d | %s | %s |'%(b,ln,w,why))
W('')
W('### 5.4 Unit symbols in prose (%d occurrences)\n'%len(PROSE))
W('| file:line | token | context |')
W('|---|---|---|')
for b,ln,w,why in PROSE: W('| %s:%d | `%s` | %s |'%(b,ln,w,why))
W('')
W('### 5.5 Headings, table headers and captions naming a unit (%d)\n'%len(HEAD))
W('| file:line | kind | what |')
W('|---|---|---|')
for b,ln,k,why,must in HEAD: W('| %s:%d | %s | %s |'%(b,ln,k,why))
W('')
W('## 6. Commands\n')
W('### 6.1 Shell\n')
W('```bash')
W('cd /home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit')
W('wc -l /tmp/slice3.txt                      # 49 paths, one per line, no extension')
W(r"grep -c '\mathrm' articles_physics/<file>.md   # 2182 total: 2044 braced, 138 unbraced")
W(r"grep -nE '\mathrm\{[^}]*\}' articles_physics/<file>.md   # first pass, per file")
W(r"grep -nE '^#' articles_physics/<file>.md | grep -E 'GeV|TeV|MeV|keV|eV|kg|cm|mm|nm|fm|Hz|Pa'")
W(r"grep -nE 'kilogram|metre|meter|millimetre|nanometre|electronvolt|second' articles_physics/<file>.md")
W("python3 - <<'EOF' ... EOF      # header-row scan: '|' row whose next line is |---|, matched against")
W(r"                               # \(kg\)|(GeV)|... and \(\mathrm{...}\) cells")
W(r"md5sum articles_physics/<file>.md   # compared against §6.3")
W('```')
W('### 6.2 The measuring script (all counts in parts 1–5)\n')
W('```python')
W(open('/tmp/gen3.py').read())
W('```')
W('### 6.3 Snapshot: md5 of the 49 files as measured\n')
W('```')
for h in md5: W(h)
W('```')
open('articles_internal/audits/dimensional-sweep-tokens-3.md','w').write('\n'.join(L)+'\n')
print('written',len(L),'lines; real',real,'files',len(filesA),'nonunit',non,'coll',nonuni,len(collmap),'B',sum(totB.values()),len(filesB),'C',sum(len(v) for v in perC.values()),'T',sum(len(v) for v in perT.values()),'clean',len(clean),'head',len(HEAD),'D',len(D))

```
### 6.3 Snapshot: md5 of the 49 files as measured

```
eaf78fafdf36b43168b5437a93ec5cf6  the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.md
d47e96df2c2498d2fd173eec4dfbe4a4  the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.md
4905aa5f6d1cebe6151a005d95169274  the-equation-of-state-and-the-barotropic-condition.md
9e79cf8e3228b485745ef36abe054585  the-excitation-ladder-theory-of-flavour.md
80589a1f9046f5bd68d2161d4ab1134c  the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.md
abcdfd8d30ce5c3c6d740d4b5a33f80c  the-fluid-wave-correspondence-which-constant-each-field-carries.md
95235d7d448aa0abb6e15c20512211bc  the-force-content-of-the-primordial-model-one-connection-a-nine-dimensional-kernel-and-rank-five.md
7d9b8da915cad95c7058d926fdc4c61a  the-four-products-composition-probability-causality-and-the-indefinite-form.md
f60e3f6cac8de553c4d9bef038362991  the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge.md
e17b80a64c55d711d86683797ef1f4e6  the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.md
eb5ee397256ad573f7bff5b49c06ffde  the-gauge-identity-the-anomaly-and-the-axioms-of-qcd.md
9e85f4a17913576890592c4ca9877bf2  the-gauge-loop-is-absent-not-small.md
dae37519481e07e8bdc305e0cf59d29d  the-generating-functional-of-the-standard-model-sources-fixing-the-ghosts-and-the-angle.md
0c876a1039eb47ebc394575ec79b9dd7  the-glauber-gluon-the-mode-the-corner-keeps-and-the-coulomb-one-it-drops.md
c184d35a90b49799dac78875f4f6618c  the-h-norm-amplitude-and-frame.md
5ae1cc1173a592826747826e5a700bce  the-hierarchy-problem-and-naturalness.md
efb47dd6656a9a137d8ff4d59bf6514f  the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.md
4e7994ff914bafc0897c125be7b3d3d6  the-hyperfine-splitting-as-a-corner-only-number-113-mev-and-the-scaling-that-fails.md
929810d6961078c26cfe602cba622962  the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.md
daad8f5a57fafdc1d684099dd645cb7a  the-lagrangian-and-the-higgs-field.md
d20dbe5639947ad01262d018746e110c  the-lagrangian-and-the-nonlinear-sigma-model.md
d25b007304708aa682cd6ee87952e26a  the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling.md
a9d697db05a049264afc2553316347ba  the-lagrangian-and-the-w-and-z-bosons.md
dc18a86cee5a00aa46748f4aad3b09c2  the-lagrangian-and-the-weak-force.md
3e7c40d0b22f2d7ffdb69f56e130b164  the-lamb-log-the-scaling-z-alpha-to-the-fifth-and-the-beta-inherited-unchanged.md
0184bf33f74ef608bf12d44fbab3dcc2  the-landau-pole-triviality-and-vacuum-stability.md
41215969951f17f6918e1adbe928113d  the-ledger-of-two-collapses-in-a-non-abelian-theory-terms-that-survive-and-charges-that-precess.md
1ed71776ccdfbb1b9d6ed3bd6b0b1746  the-local-thermal-structure-kb-as-the-scale-of-imaginary-time.md
a275bc4f440e4e8d90ae4e3a15fad128  the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.md
64ea04e582dac719ea410dca9ed75d34  the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill.md
71aae878234faf1c48267dbd308e8798  the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model.md
34fa3ed85603c27c10b27c60615bf34a  the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner.md
02b67512e82b55431cc1fb7b910805a1  the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.md
3bcd4935f00457bbd337d823d3c69ed9  the-non-quantum-limit-of-the-biquaternion-model.md
7abb2f7a945e005720d070f0afa04e6b  the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form.md
1ccedf5fbf2357b439d3f10531258293  the-nonlinear-sigma-model-in-biquaternionic-form.md
cf5aafd302bf96c3bf448506b6ac7b22  the-octet-is-repulsive-plus-one-sixth-against-minus-four-thirds.md
ba2de5a16af2f316b91bd56dae84777d  the-one-coupling-that-returns-the-standard-model.md
2fffd90f977d7e81fa797090ad816cad  the-one-dimensional-reverse-map-characteristics-kdv-hopf.md
1af3f1ec2e363f76386b478a45d52717  the-one-error-bar-the-phase-cannot-own.md
6f5b0808973dd46ef896e29d9123008c  the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient.md
004b740dbf9c47d06bd473e58d6be241  the-one-loop-coefficient-of-the-case-with-no-force.md
6f2a554dd09172039d413a29d954d4e9  the-osterwalder-schrader-axioms-in-biquaternionic-form.md
6f11bbd3f00e790701f439e4709d34df  the-ozi-rule-a-theorem-at-n-equals-infinity-and-a-rule-at-n-equals-three.md
d4ce988f01bd1b9af114ca54cb2b6731  the-partition-two-invariants-and-four-regimes.md
6ed1f2f073f27f253659234367bd6926  the-parton-model-and-deep-inelastic-scattering.md
27121da64e8baf31dd6bb86c2112a37d  the-phase-has-a-screening-length-after-all.md
b97de89d7eb7e410db3e93f046b8b3ce  the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.md
e10185a202721cbc83cff8cfd6e79189  the-pmns-matrix-and-lepton-mixing.md
```
