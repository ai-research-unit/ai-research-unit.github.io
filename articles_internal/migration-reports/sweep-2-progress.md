# __Migration to Original Planck Units: Sweep 2, Progress__

Internal working note, 2026-12-06. Scope: the 44 articles of `articles_internal/audits/_sweep-list-2.txt`. Authority: *Physics Units and the Original Planck Units*. Procedure: `articles_internal/migration-runbook-original-planck-ratios.md`.

**Status: 3 of the 44 article pairs migrated and verified. 41 remain.** No commit made; the changes sit in the working tree on branch `purge/hats`, beside pre-existing uncommitted work (`asymptotic-freedom-...`, `the-landau-pole-...`) that this pass did not touch.

## 1. Migrated articles

### `six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound`

Values replaced (prose and tables at three figures, source count elsewhere):

| before | after |
|---|---|
| $230\ \mathrm{TeV}$ | $7.52\times10^{-15}$ |
| $250\ \mathrm{TeV}$ (and $2.5\times10^{2}\ \mathrm{TeV}$, $2.5\times10^{5}\ \mathrm{GeV}$) | $8.17\times10^{-15}$ |
| $270\ \mathrm{TeV}$ (quoted as $2.7\times10^{2}$) | $8.82\times10^{-15}$ |
| $449\ \mathrm{TeV}$ | $1.47\times10^{-14}$ |
| $271\ \mathrm{TeV}$ | $8.86\times10^{-15}$ |
| $233\ \mathrm{TeV}$ (and $2.33\times10^{5}\ \mathrm{GeV}$) | $7.61\times10^{-15}$ |
| $68.2\ \mathrm{TeV}$, $68\ \mathrm{TeV}$ | $2.23\times10^{-15}$, $2.22\times10^{-15}$ |
| $79\ \mathrm{TeV}$ | $2.58\times10^{-15}$ |
| $10^{15}\ \mathrm{GeV}=10^{12}\ \mathrm{TeV}$ | $3.27\times10^{-5}$ |
| $1.4\times10^{-25}\ \mathrm{kg}$ | $2.57\times10^{-18}$ |
| $1.426\,13\times10^{-25}\ \mathrm{kg}$ | $2.61\times10^{-18}$ |
| $80.4\ \mathrm{GeV}$ (the $M_W/M_X$ display) | $2.63\times10^{-18}$ |

Unit words and headers removed: the section title "The Bound: Two Hundred and Fifty Teraelectronvolts" became "The Bound: The Scale the Kaon Decay Fixes"; "at two hundred and fifty teraelectronvolts" became a number; "a few teraelectronvolts" became "a few times $10^{-17}$"; the table row "in TeV | $2.5\times10^{2}$ TeV" was replaced by the round scale itself; the symbol table dropped "in TeV".

Constants: none to delete. The $c$ in $\mathcal L_{\text{eff}}\supset(c/M_X^{2})\mathcal O^{(6)}$ is a Wilson coefficient, not the speed of light, and is left standing.

Sentence placed after the second boxed display in the Introduction, at the first number of Planck units.

### `the-baryon-as-n-quarks-why-only-one-mass-grows`

| before | after |
|---|---|
| $0.94\ \mathrm{GeV}$ | $3.07\times10^{-20}$ |
| $0.313\ \mathrm{GeV}$ ($0.3133$) | $1.02\times10^{-20}$ |
| $0.776\ \mathrm{GeV}$ | $2.54\times10^{-20}$ |
| $1.57\ \mathrm{GeV}$ | $5.13\times10^{-20}$ |
| $1.567\ \mathrm{GeV}$ | $5.12\times10^{-20}$ |
| $0.84\ \mathrm{fm}$ | $2.07\times10^{19}$ |
| $1.58\ \mathrm{GeV}/\mathrm{fm}^{3}$ | $3.43\times10^{-78}$ |

The density display was recomputed from the converted cells, $3.07\times10^{-20}/(2.07\times10^{19})^{3}=3.45\times10^{-78}$, rather than from the rounded density. Two bare magnitudes in the commentary ("is $0.313$ and the meson's is $0.776$") were converted with the rest.

Sentence placed before the boxed answer, at the first display of Planck numbers.

### `the-eight-weyl-fields-above-m-c`

| before | after |
|---|---|
| $9.1\times10^{-31}\ \mathrm{kg}$ (two sites in the mirror, one in the article) | $1.67\times10^{-23}$ |

Sentence placed after the paragraph that carries the number.

## 2. Verification

```
node /tmp/ktx/check2.js <each of the six files>
six-leptoquarks.md                        checked 176 spans, 0 failed
six-leptoquarks_simplified.md              checked 111 spans, 0 failed
the-baryon-as-n-quarks.md                  checked 128 spans, 0 failed
the-baryon-as-n-quarks_simplified.md        checked 44 spans, 0 failed
the-eight-weyl-fields-above-m-c.md         checked 144 spans, 0 failed
the-eight-weyl-fields-above-m-c_simplified.md  checked 93 spans, 0 failed
```

```
grep -nE '\\mathrm\{(GeV|MeV|TeV|keV|eV|kg|fm|nm|cm|mm)\}|\b(GeV|MeV|TeV|keV|fm|nm)\b' <six files>
(no output)
grep -c 'We work in the Original Planck Units' <six files>
1 in each file
```

## 3. What blocks the remaining 41

**A class of article whose claim is the constants themselves.** `the-classical-electron-radius-and-the-compton-wavelength-two-lengths-the-corner-cannot-reconcile` argues that the classical corner owns $e$, $m_e$, $c$ but not $h/2\pi$, so it can build $r_e$ and cannot build $\lambda_{m_e}$. Deleting $c$ and $h$ from its displays deletes the distinction the article is about: "Sending $h/2\pi\to0$ sends it to zero" has no referent once $h=1$. The numbers convert cleanly ($r_e=6.96\times10^{19}$, $\lambda_{m_e}=5.99\times10^{22}$, $a_0=1.31\times10^{24}$), but the prose claim does not survive a mechanical pass. **Recorded as blocked, not migrated.**

The same shape recurs in the articles whose titles name a constant or a threshold: `the-density-that-does-not-know-h-...`, `the-cutoff-at-m-e-...`, `the-corner-with-no-theory-side-number-...` (whose displays are ratios of $1\ \mathrm{eV}$ to $0.511\ \mathrm{MeV}$ and $173\ \mathrm{GeV}$), and the running-coupling articles.

**The token inventory understates the work.** Several files listed with one or two $\mathrm{...}$ tokens carry a dozen bare units: `the-classical-electron-radius-...` has one token and eleven `$...$ m`/`$...$ eV` values; `the-corner-with-no-theory-side-number-...` has one token and five bare energies. Per-file cost is set by the bare and hybrid shapes, not by the token count.

**Per-unit symbols.** `l_P^{2}\Box_\Phi`, `l_P^{-2N}`, `l_P^{4N}` in the biquaternion articles are not units and no unit sweep will see them; they need the operator rewrite of runbook §*The Four Deletions* item 1.

## 4. Remaining articles (41), by `\mathrm{...}` unit-token count

| file | tokens |
|---|---|
| `the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description` | 43 |
| `the-conformal-group-in-biquaternionic-form` | 40 |
| `subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form` | 32 |
| `the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered` | 19 |
| `spin-fluid-physics-in-biquaternionic-form` | 15 |
| `the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form` | 13 |
| `the-applications-of-qcd-the-parton-model-jets-and-hadron-structure` | 12 |
| `the-dimension-six-operator-count-tr-f-cubed-and-its-siblings` | 10 |
| `the-electric-dipole-moment-and-the-biquaternion-anti-hermitian-structure` | 10 |
| `the-coefficient-at-work-the-strong-running-the-landau-pole-and-the-content-meter` | 9 |
| `the-effective-optical-metric-of-the-local-complex-structure` | 9 |
| `the-charge-theorem-the-sextet-cannot-be-recomposed-into-the-weak-pair` | 8 |
| `the-chiral-condensate-an-order-parameter-the-corner-produces-and-cannot-compute` | 7 |
| `the-closed-time-path-action-one-action-on-two-branches` | 6 |
| `superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map` | 5 |
| `the-corner-the-parameters-cannot-price-z-alpha-squared-is-hydrogen-s` | 5 |
| `squeezing-beyond-the-biquaternion-algebra` | 4 |
| `the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section` | 4 |
| `the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart` | 4 |
| `the-direction-the-remainder-grows-alpha-over-pi-at-the-electron-mass-and-at-m-z` | 4 |
| `the-effective-theory-of-qcd-chiral-perturbation-theory-the-derivative-cut-and-the-matching-at-the-qcd-scale` | 4 |
| `relativistic-mechanics-from-the-dirac-wave` | 3 |
| `the-bound-that-becomes-zero` | 3 |
| `the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form` | 3 |
| `relativistic-non-quantum-approximation-...-the-ledger-that-does-not-move` | 2 |
| `reserved-letters-conventions` | 2 |
| `static-chromo-coulomb-exact-at-zeroth-order-and-wrong-at-first` | 2 |
| `su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form` | 2 |
| `the-aharonov-casher-effect-in-biquaternionic-form` | 2 |
| `the-corner-that-was-made-of-the-coupling` | 2 |
| `the-corner-whose-expansion-parameter-is-another-corner-s-v-against-alpha-s` | 2 |
| `the-cutoff-at-m-e-the-positron-threshold-as-the-corners-own-error-bar` | 2 |
| `the-direction-of-the-running-what-the-sign-of-b-zero-says-and-what-it-does-not` | 2 |
| `the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background` | 2 |
| `the-broken-vacuum-the-matrix-direction-id-the-negative-minimum-and-the-classical-source` | 1 |
| `the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant` | 1 |
| `the-classical-electron-radius-and-the-compton-wavelength-two-lengths-the-corner-cannot-reconcile` | 1 |
| `the-corner-with-no-theory-side-number-v-squared-over-four-and-nothing-else` | 1 |
| `the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case` | 1 |
| `the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory` | 1 |
| `the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion` | 1 |

## 5. Commands run

```
# conversion constants and arithmetic
python3 /tmp/mig/units.py

# per-article replacement lists (each asserts every old string occurs once,
# and the file is written only if all assertions pass)
python3 /tmp/mig/six.py
python3 /tmp/mig/six_s.py
python3 /tmp/mig/baryon.py

# KaTeX
node /tmp/ktx/check2.js articles_physics/<slug>.md
node /tmp/ktx/check2.js articles_physics_simplified/<slug>_simplified.md

# residual units
grep -nE '\\mathrm\{(GeV|MeV|TeV|keV|eV|kg|fm|nm|cm|mm)\}|\b(GeV|MeV|TeV|keV|fm|nm)\b' <files>

# review
git --no-pager diff articles_physics/six-leptoquarks-... .md
```

The conversion multipliers are the runbook entries: $\mathrm{m}\,2.468\,313\times10^{34}$, $\mathrm{s}\,7.399\,815\times10^{42}$, $\mathrm{kg}\,1.833\,009\times10^{7}$, $\mathrm{K}\,2.815\,830\times10^{-33}$, $\mathrm{J}\,2.039\,497\times10^{-10}$, $\mathrm{C}\,2.127\,073\times10^{17}$, $\mathrm{GeV}\,3.267\,635\times10^{-20}$, $\mathrm{TeV}\,3.267\,635\times10^{-17}$, $\mathrm{MeV}\,3.267\,635\times10^{-23}$, $\mathrm{eV}\,3.267\,635\times10^{-29}$, $\mathrm{fm}\,2.468\,313\times10^{19}$, $\mathrm{nm}\,2.468\,313\times10^{25}$.
