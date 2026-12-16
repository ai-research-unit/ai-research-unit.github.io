# __Migration Shards: Step One Applied Category by Category__

Internal working note, 2026-12-05. The shard assignment for the step-one
migration described in *Migration to Original Planck Ratios: Step One, the
Procedure*. One shard per agent; a shard is worked top to bottom, in order,
one article at a time, article and simplified mirror together.

**Read the runbook first.** `articles_internal/migration-runbook-original-planck-ratios.md`.
Nothing in this file overrides it.

**A shard is done when** every article on it has been migrated in both
directories, `git status` is clean, and the per-shard report is written.

## Progress

**The census, taken 2026-12-05 before the shards were dispatched.** It is project state, not procedure, and it is here because the procedure note does not carry perishable numbers.

| Count | Value |
|---|---|
| Articles in the physics menu (`physics.md`) | $1046$ |
| Menu links | $1061$ |
| Article files in `articles_physics/` | $1046$ |
| Files with no menu entry | $0$ |
| Articles carrying at least one `\mathrm{unit}` token | $200$ |
| Total token occurrences in those articles | $1779$ |

**The $1061$ is not a duplicate count.** Fifteen articles are linked a second time from a child model section, and every one of those second links carries a comment beginning "the parent's" — it cites the parent rather than restating it. Both menus agree: $1046$ articles, $1061$ links, no broken link, no orphan.

**The tokens, by unit.** `GeV` $426$, `kg` $253$, `TeV` $229$, `MeV` $200$, `m` $175$, `s` $143$, `eV` $69$, `K` $62$, `J` $54$, `T` $54$, `C` $50$, `keV` $14$, `MHz` $10$, `cm` $8$, the remainder single digits. The five worst articles carry $135$, $69$, $66$, $62$ and $53$ tokens.

**Zero is the target and the count is the measure.** Recount after the merges, per article and in total.

## Shard totals

| Shard | Category | Articles | Agent |
|---|---|---|---|
| 1.1 | Biquaternion Universe | 48 | running |
| 2.1 | Relativity | 47 | running |
| 2.2 | Relativity | 47 | running |
| 3.1 | Generic Model | 58 | running |
| 3.2 | Generic Model | 58 | running |
| 3.3 | Generic Model | 57 | running |
| 4.1 | Primordial Model | 51 | running |
| 4.2 | Primordial Model | 51 | running |
| 5.1 | Primordial Model Force-Free | 27 | running |
| 6.1 | Primordial Model Traceless-Yukawa | 26 | running |
| 7.1 | Primordial Model Massless-Traceless | 32 | running |
| 8.1 | Primordial Model Massless-Scalar | 30 | running |
| 9.1 + 10.1 | Degenerate-Scalar + No-Scalar, one agent | 58 | running |
| 11.1 | Standard Model Force-Free | 53 | running |
| 12.1 | Quantum Chromodynamics | 58 | running |
| 13.1 | Quantum Electrodynamics | 96 | running |
| 14.1 | Gravity and Cosmology | 47 | running |
| 15.1 | Standard Model | 51 | running |
| 15.2 | Standard Model | 51 | running |
| 15.3 | Standard Model | 50 | running |
| 15.4 | Standard Model | 50 | running |
| | | **1046** | |

**The partition is complete: every one of the 1046 articles is on exactly one shard.**


## Category 1 — 48 articles, 1 shard(s)

### Shard 1.1 — 48 articles, lines 1 to 48

- `introduction-to-the-biquaternion-universe`
- `ai-physics-review`
- `why-biquaternions`
- `why-complexify-spacetime`
- `the-quantum-relativity-tension-and-the-biquaternion-framework`
- `the-biquaternion-universe-as-an-improvement-of-the-quaternionic-quantum-theory`
- `a-brief-history-of-biquaternions-in-physics`
- `the-unit-metric-in-the-biquaternion-universe`
- `the-temporal-dimension-why-the-temporal-unit-is-the-identity`
- `the-local-complex-structure-and-the-speed-of-light`
- `energy-and-information-four-conservation-laws-from-one-identity`
- `the-mass-shell-and-the-scalar-part`
- `the-spectral-triple-of-the-biquaternion-algebra`
- `the-biquaternion-framework-and-the-canonical-commutation-relation-an-independent-axiom`
- `the-generalized-bloch-ball-for-spin-1-in-the-biquaternion-framework`
- `the-majorana-representation-in-biquaternionic-form`
- `the-berry-phase-and-geometric-phases-in-biquaternionic-form`
- `the-kinetic-momentum-a-bracket-that-does-not-close`
- `biorthogonal-quantum-mechanics-and-the-biquaternion-spectrum`
- `idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone-in-the-biquaternion-algebra-the-light-cone`
- `causality-and-the-light-cone-as-an-information-barrier-in-biquaternionic-form`
- `relational-time-from-the-sector-exchange-the-material-and-informational-clocks`
- `the-symplectic-form-and-the-biquaternion-norm-cone`
- `pancharatnams-phase-and-the-polarization-sphere-in-biquaternionic-form`
- `what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions`
- `the-compact-sector-of-the-biquaternions-is-u2`
- `the-computational-cost-of-biquaternion-arithmetic`
- `reading-an-extra-component-the-gursey-default-the-reversion-test-and-the-prior-art-warning`
- `the-hierarchy-problem-and-naturalness`
- `the-landau-pole-triviality-and-vacuum-stability`
- `three-gaps-in-the-standard-model`
- `what-would-count-as-a-test-the-four-conditions-and-the-barrier-of-empirical-equivalence`
- `the-quantum-classical-divide-in-the-biquaternion-framework`
- `the-qutrit-problem-three-level-systems-outside-the-biquaternion-algebra`
- `squeezing-beyond-the-biquaternion-algebra`
- `algebra-and-element-conventions`
- `product-and-form-conventions`
- `norm-and-pairing-conventions`
- `special-element-conventions`
- `frame-and-metric-conventions`
- `matrix-representations-conventions`
- `operator-and-calculus-conventions`
- `index-and-notation-conventions`
- `physics-units-and-the-original-planck-units`
- `common-elements-conventions`
- `reserved-letters-conventions`
- `conceptual-conventions`
- `the-three-scales-as-the-three-continuations`

## Category 2 — 94 articles, 2 shard(s)

### Shard 2.1 — 47 articles, lines 1 to 47

- `introduction-to-the-biquaternion-algebra-physical-interpretations`
- `the-algebraic-vocabulary-element-conjugations-six-subspaces-and-two-ledgers`
- `the-axf-matrices-axis-free-integer-entries`
- `the-pauli-pair-and-the-gamma-frame-which-statements-survive-conjugation`
- `idempotents-ideals-and-observables`
- `the-modules-what-the-algebra-acts-on`
- `the-spectrum-and-the-two-modes`
- `the-four-products-composition-probability-causality-and-the-indefinite-form`
- `the-four-forms-and-the-four-norms`
- `the-h-norm-amplitude-and-frame`
- `the-n-norm-mass-angle-and-the-cone`
- `the-k-norm-and-the-indefinite-structure`
- `relations-between-the-n-norm-and-spectral-regularity-and-degeneracy`
- `the-n-degenerate-spectrally-degenerate-sector-nilpotent-elements`
- `relations-between-the-n-norm-and-spectral-regularity-and-degeneracy-the-group-of-invertibles`
- `the-two-sectors-the-hermitian-split-and-the-four-bridges`
- `the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis`
- `the-spin-zero-centre-subspace`
- `the-spin-half-spaces`
- `the-spin-one-anti-hermitian-subspace`
- `rotor-spin-pair-and-carrier-a-survey-of-the-closure-block`
- `the-operators-of-the-algebra`
- `biquaternion-physical-interpretation-of-operator-chirality`
- `the-derivative-the-field-and-the-transform`
- `the-harmonic-analysis-a-change-of-description`
- `the-exponential-and-its-three-pairings`
- `the-quadratic-map-and-the-singular-sets`
- `the-lorentz-transformation-as-a-biquaternionic-rotation`
- `introduction-to-the-lorentz-group-in-biquaternionic-form`
- `the-lorentz-group-in-biquaternionic-form-structure-and-representations`
- `the-group-of-unit-norm-biquaternions`
- `the-two-actions-of-one-group-adjoint-and-congruence`
- `the-two-sheeted-cover-and-the-topology-of-boosts`
- `the-isomorphisms-and-their-dimensions`
- `the-2x2-matrix-model`
- `the-lorentz-group-as-biquaternion-norm-automorphisms`
- `the-six-generators-and-their-commutators`
- `the-two-commuting-complex-triples`
- `the-two-casimirs-of-the-lorentz-algebra`
- `the-cartan-subalgebra-the-roots-and-the-three-real-forms`
- `the-exponential-map-from-algebra-to-group`
- `similitudes-between-biquaternion-rotors-and-hamiltonian-flow`
- `the-cartan-decomposition-every-lorentz-transformation-as-a-boost-and-a-rotation`
- `the-spectrum-of-a-lorentz-rotor-what-two-eigenvalues-leave-undetermined`
- `boosts-and-rotations-commute-on-collinear-axes`
- `composition-of-two-boosts-the-commutator-table-and-non-additivity`
- `the-wigner-angle-of-two-boosts`

### Shard 2.2 — 47 articles, lines 48 to 94

- `the-four-kinds-of-frame-transformation`
- `the-spinor-representation-of-the-lorentz-group-in-biquaternionic-form`
- `the-spinor-module-in-biquaternionic-form-and-its-lorentz-action`
- `the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane`
- `p-t-and-the-representation-labels`
- `the-finite-dimensional-representations-and-their-unitarity-defect`
- `the-principal-series-and-the-complementary-series`
- `the-conformal-group-in-biquaternionic-form`
- `the-so4-route-to-the-euclidean-frame-an-alternative-to-the-imaginary-time-coordinate`
- `paravectors-and-the-geometry-of-spacetime`
- `four-vectors-and-the-interval`
- `the-n-regular-spectrally-regular-sector-apotent-elements`
- `the-n-degenerate-spectrally-regular-sector-scaled-idempotent-elements`
- `the-n-degenerate-spectrally-regular-sector-the-null-cone-the-massless-boundary`
- `the-invariant-measure-on-the-mass-shell`
- `the-n-regular-spectrally-degenerate-sector-scaled-unipotent-elements`
- `the-field-strength-as-the-sum-of-two-self-dual-halves`
- `the-dirac-pair-and-the-mass-term`
- `velocity-space-as-hyperbolic-geometry-in-biquaternionic-form`
- `aberration-and-the-sky-the-boost-as-a-mobius-flow`
- `the-celestial-sphere-of-the-null-cone-null-directions-chirality-and-the-phase`
- `the-relativistic-exchange-of-information-and-clock-synchronisation-in-biquaternionic-form`
- `length-contraction-and-time-dilation-projections-not-deformations`
- `the-poincare-group-and-the-biquaternion-frame`
- `wigners-classification-two-casimirs-three-orbits`
- `the-little-group-of-a-massive-particle-su2`
- `the-little-group-of-a-null-momentum-e2`
- `relativistic-mechanics-in-biquaternionic-form`
- `the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form`
- `the-relativistic-two-body-problem-in-biquaternionic-form`
- `the-eigenspinor-the-lorentz-rotor-as-a-function-of-proper-time`
- `the-relativistic-central-force-problem-in-biquaternionic-form`
- `exercise-boosting-a-four-velocity-and-rapidity-composition`
- `exercise-the-thomas-precession`
- `exercise-the-relativistic-doppler-effect`
- `exercise-four-momentum-conservation-in-a-collision`
- `exercise-the-relativistic-kinematics-of-a-two-body-decay`
- `states-observables-and-the-born-weight`
- `the-lorentz-group-on-the-bloch-ball`
- `bures-isometries-of-the-bloch-ball`
- `the-exceptional-point-of-a-boosted-state`
- `the-fubini-study-geometry-and-the-biquaternion-norm`
- `the-wigner-rotation-in-a-single-state-and-in-a-traced-pair`
- `the-wigner-rotation-and-the-information-content-of-a-boost-in-biquaternionic-form`
- `the-informational-reading-of-the-wigner-angle`
- `two-readings-of-one-transformation-a-comparison`
- `the-sector-map-and-its-exact-parts`

## Category 3 — 173 articles, 3 shard(s)

### Shard 3.1 — 58 articles, lines 1 to 58

- `the-same-architecture-underlies-every-action-based-model-in-the-corpus-from-the-lagrangian-to-the-fluid-and-the-thermal-state`
- `the-carrier-roster-three-spins-and-no-fourth`
- `spin-1-the-vector-carrier-its-action-and-its-three-states`
- `spin-half-the-plane-carrier-the-idempotent-and-the-ideal`
- `spin-zero-the-line-carrier-the-centre-and-the-scalar`
- `the-invariant-density-which-pairing-the-action-can-integrate`
- `what-a-group-can-accept-a-carrier-must-transform-in-a-representation`
- `which-terms-survive-and-what-invariance-cannot-decide-a-linear-condition-and-the-coefficients-it-leaves-open`
- `one-obstruction-four-groups-the-gauge-mass-that-is-never-admitted`
- `the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search`
- `two-filters-that-never-meet-invariance-and-helmholtz`
- `the-lagrangian-of-a-model-four-declarations-fix-one-density`
- `the-complete-action-of-a-model-the-integral-of-any-density`
- `the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension`
- `ostrogradsky-or-why-no-rung-goes-past-two-derivatives`
- `hamiltonian-field-theory-in-biquaternionic-form`
- `the-dirac-bergmann-algorithm-first-and-second-class-constraints`
- `noethers-theorem-in-biquaternionic-form`
- `stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form`
- `the-minimal-coupling-in-biquaternionic-form`
- `the-covariant-derivative-and-connection-in-biquaternionic-form`
- `connection-curvature-and-the-bianchi-identity-in-biquaternionic-form`
- `non-abelian-connections-in-biquaternionic-form`
- `the-yang-mills-equation-in-biquaternionic-form`
- `particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order`
- `differentiating-a-first-order-transport-law-force-transport-and-product-rule-terms`
- `a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead`
- `the-mode-expansion-peter-weyl-the-fourier-transform-and-the-character-expansion`
- `the-lagrangian-and-the-second-quantisation`
- `the-quantisation-hub-the-sixteen-articles-that-import-the-promotion`
- `the-functional-integral-in-biquaternionic-form`
- `the-biquaternion-vacuum-as-a-minimal-idempotent`
- `fock-space-and-creation-annihilation-operators-in-biquaternionic-form`
- `the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form`
- `the-superalgebra-reading-and-the-odd-extension-in-biquaternionic-form`
- `the-hermitian-gns-construction-in-the-biquaternion-framework`
- `bogoliubov-transformations-in-biquaternionic-form`
- `the-reeh-schlieder-theorem-under-the-biquaternion-framework`
- `the-spin-statistics-theorem-in-biquaternionic-form`
- `the-chain-after-the-action-from-the-integral-to-the-cross-section`
- `the-expectation-value-and-the-correlation-function-from-the-vacuum-expectation-to-g-n`
- `the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion`
- `the-wick-theorem-in-biquaternionic-form`
- `the-functional-determinant-in-biquaternionic-form`
- `the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form`
- `the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form`
- `the-feynman-propagator-in-biquaternionic-form`
- `the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram`
- `the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation`
- `the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude`
- `the-leading-order-tree-diagrams-as-the-stationary-phase-and-the-ladder-to-the-observables`
- `the-s-matrix-in-biquaternionic-form`
- `the-lsz-reduction-formula-in-biquaternionic-form`
- `crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them`
- `the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs`
- `the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling`
- `the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent`
- `the-renormalization-group-in-biquaternionic-form`

### Shard 3.2 — 58 articles, lines 59 to 116

- `wilsonian-blocking-as-a-quantum-channel-fixed-points-are-isometries-and-entropy-is-not-monotone-in-scale`
- `scheme-dependence-as-a-field-redefinition-which-running-couplings-survive`
- `the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves`
- `the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace`
- `the-vacuum-polarization-transversality-and-the-four-diagrams`
- `the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a`
- `the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states`
- `the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds`
- `the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four`
- `the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem`
- `the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy`
- `assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying`
- `several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop`
- `the-coefficient-across-su-n-a-table-at-seven-group-ranks`
- `the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from`
- `the-direction-of-the-running-what-the-sign-of-b-zero-says-and-what-it-does-not`
- `one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase`
- `the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace`
- `the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine`
- `the-content-meter-and-the-size-of-the-truncation`
- `the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion`
- `integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another`
- `bosonization-in-two-dimensions-in-biquaternionic-form`
- `the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action`
- `brst-symmetry-in-biquaternionic-form`
- `the-connection-path-integral-in-biquaternionic-form`
- `redundancy-and-the-information-in-the-orbit-in-biquaternionic-form`
- `interpretation-of-the-wick-rotation-in-the-biquaternion-universe`
- `the-osterwalder-schrader-axioms-in-biquaternionic-form`
- `the-wightman-axioms-fields-as-distributions-the-spectrum-condition-and-the-reconstruction`
- `the-conformal-anomaly-in-biquaternionic-form`
- `the-index-theorem-and-the-zero-mode-count-in-biquaternionic-form`
- `the-relativistic-quantum-space-as-a-fluid`
- `the-current-algebra`
- `the-non-uniqueness-of-the-spin-half-fluid`
- `the-sign-epsilon-and-the-rigidity-constraint-on-sigma-10`
- `spin-velocity-locking-on-the-degenerate-sector`
- `the-domain-of-the-polar-decomposition-invertible-elements-and-the-zero-divisor-cone`
- `the-two-scales-of-the-field-the-proper-density-and-the-euclidean-size`
- `the-massless-fluid-where-the-label-and-value-charts-both-fail`
- `criterion-for-a-fluid-equation-one-polar-coordinates-euler-lagrange-equation-not-a-combination`
- `five-steps-from-a-lagrangian-to-fluid-equations`
- `the-spare-derivative-in-the-polar-chart`
- `base-valued-versus-internal-flow-velocity-a-test-separating-force-laws-from-momentum-balances`
- `the-pauli-fluid-continuity-the-guidance-equation-and-the-spin-current-in-the-non-relativistic-quantum-band`
- `schrodinger-fluid-equations-from-the-polar-action`
- `charged-schrodinger-fluid-equations-from-the-polar-action`
- `the-classical-scalar-fluid-a-perfect-fluid-whose-density-is-the-energy-and-whose-flow-is-the-gradient`
- `the-euler-and-continuity-equations-in-biquaternionic-form`
- `the-vorticity-form-and-the-irrotational-condition`
- `viscosity-and-the-rayleigh-dissipation-function`
- `the-equation-of-state-and-the-barotropic-condition`
- `the-reverse-madelung-map-fluid-to-nonlinear-wave`
- `the-fluid-wave-correspondence-which-constant-each-field-carries`
- `the-clebsch-potentials-and-the-rank-of-the-vorticity`
- `the-one-dimensional-reverse-map-characteristics-kdv-hopf`
- `superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map`
- `impurity-in-a-boosted-frame`

### Shard 3.3 — 57 articles, lines 117 to 173

- `inverse-temperature-as-a-rapidity`
- `the-gibbs-path-is-not-a-group-orbit`
- `curies-law-for-the-bloch-radius-expansion-error-and-saturation`
- `the-thermal-circle-inverse-temperature-is-an-inverse-time`
- `the-kms-condition-and-the-biquaternion-framework`
- `the-local-thermal-structure-kb-as-the-scale-of-imaginary-time`
- `the-hermitian-tomita-takesaki-theory-under-the-biquaternion-framework`
- `the-modular-hamiltonian-in-biquaternionic-form`
- `thermal-time-and-the-modular-flow-in-the-biquaternion-framework`
- `the-partition-function-in-biquaternionic-form`
- `the-free-energy-functional-at-finite-temperature`
- `coarse-graining-and-the-biquaternion-entropy-functional`
- `quantum-thermodynamics-in-biquaternionic-form`
- `the-matsubara-thermal-formalism-in-biquaternionic-form`
- `equilibrium-partition-function-in-a-moving-frame`
- `the-closed-time-path-action-one-action-on-two-branches`
- `the-schwinger-keldysh-formalism-in-biquaternionic-form`
- `the-discrete-lattice-and-the-thermal-circle`
- `the-wigner-function-in-biquaternionic-form`
- `relativistic-wigner-function-and-quantum-kinetics`
- `the-local-thermal-state-of-a-fluid`
- `the-chemical-potential-is-the-phases-frequency`
- `the-equation-of-state-in-biquaternion-form`
- `the-local-entropy-current`
- `covariant-local-equilibrium-and-tolman-temperature`
- `causal-dissipative-fluid-physics-in-biquaternionic-form`
- `spin-fluid-physics-in-biquaternionic-form`
- `spin-conservation-and-the-frenkel-condition`
- `the-two-fluid-model-in-biquaternionic-form`
- `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation`
- `the-non-relativistic-spin-half-thermodynamics-the-pauli-gas-the-band-does-not-write-and-the-limit-that-would-produce-it`
- `the-non-relativistic-scalar-thermodynamics-two-thirds-a-negative-trace-and-the-order-of-two-limits`
- `the-classical-scalar-thermodynamics-an-interval-with-no-zero-point-sum`
- `the-classical-fluid-thermodynamics-a-barotropic-fluid-is-isentropic-and-the-heat-it-cannot-convert`
- `the-informational-sector-multi-qubit-composition-entanglement-and-entropy`
- `von-neumann-entropy-and-the-biquaternion-norm`
- `the-holevo-bound-and-accessible-information-in-biquaternionic-form`
- `povms-and-the-positive-cone-in-biquaternionic-form`
- `contextuality-and-the-kochen-specker-theorem-in-biquaternionic-form`
- `mutually-unbiased-bases-and-the-biquaternion-algebra`
- `the-bell-inequality-for-continuous-variables-in-biquaternionic-form`
- `quantum-discord-and-correlations-beyond-entanglement-in-biquaternionic-form`
- `no-cloning-and-the-algebraic-obstruction-in-biquaternionic-form`
- `decoherence-as-idempotent-projection`
- `quantum-channels-and-the-reversible-irreversible-dichotomy`
- `covariant-qubit-channels`
- `the-polar-decomposition-of-a-kraus-operator-effect-backaction-and-the-measurement-boundary`
- `superdense-coding-in-biquaternionic-form`
- `quantum-gates-and-circuits-in-biquaternionic-form`
- `quantum-error-correction-and-the-stabilizer-formalism-in-biquaternionic-form`
- `landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form`
- `maxwells-demon-and-the-informational-sector-in-biquaternionic-form`
- `the-case-as-a-named-deletion-the-row-numbered-display-and-the-six-step-audit`
- `specialisation-restriction-and-unification-three-moves-that-change-the-theory-and-no-count`
- `gauge-frame-and-total-derivative-the-moves-that-change-no-theory`
- `the-exact-corners-every-model-has-force-free-massless-and-the-closure-that-adds-no-row`
- `the-ledger-of-a-case-rows-vertices-parameters-and-the-arithmetic-that-closes`

## Category 4 — 102 articles, 2 shard(s)

### Shard 4.1 — 51 articles, lines 1 to 51

- `the-primordial-model-at-universe-creation-su4-as-a-minimal-biquaternion-compatible-symmetry`
- `the-symmetry-group-su4-of-the-primordial-model`
- `the-primordial-model-four-lines-fifteen-generators-one-declaration`
- `the-three-lines-in-su4-a-coordinate-label-on-the-fifteen-not-a-charge`
- `spin-content-of-m4c-under-its-two-su2-copies-and-su4`
- `su4-adjoint-under-the-spatial-permutation-five-triplet-orbits-and-the-multiple-of-three-rule`
- `the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators`
- `construction-of-the-axf-matrices-of-the-fifteen-generators`
- `the-commutation-table-of-the-fifteen-generators-225-entries-105-independent-80-nonzero-and-five-rules`
- `the-rotors-of-the-fifteen-generators`
- `construction-of-the-axf-matrices-of-the-rotors`
- `the-15-axf-matrices-of-the-boson-rotors-in-detail-every-matrix-every-boson-its-entries-its-role`
- `classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy`
- `the-15-axf-matrices-of-the-bosons-in-detail`
- `classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp`
- `the-eight-weyl-fields-above-m-c`
- `the-scalars-two-indices-and-the-count-sixteen`
- `an-introduction-to-flavour`
- `the-excitation-ladder-theory-of-flavour`
- `the-number-of-generations-and-the-biquaternion-algebra`
- `lepton-flavour-in-the-primordial-model`
- `the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar`
- `the-census-rule-above-m-c-four-conditions-two-counting-conventions-and-the-eighteen-candidates`
- `the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written`
- `universal-constants-of-the-primordial-model-structural-theorems-the-removable-angle-theta-four-and-fifteen-undetermined-parameters`
- `the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four`
- `the-force-content-of-the-primordial-model-one-connection-a-nine-dimensional-kernel-and-rank-five`
- `the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter`
- `the-canonical-basis-above-m-c-one-rescaling-three-costs-and-the-numbers-that-are-not-invariants`
- `the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row`
- `the-free-parts-above-m-c-three-kinetic-terms-one-derivative-and-one-coupling`
- `the-covariant-derivative-pieces-above-m-c-fifteen-a-xi-xi-and-one-hundred-and-twenty-aa-xi-xi`
- `the-gauge-self-couplings-above-m-c-aaa-aaaa-and-the-eighty-brackets`
- `fermion-masslessness-above-m-vr-one-coefficient-set-to-zero-four-dirac-masses-and-one-ratio-preserved`
- `the-fermion-connection-pieces-above-m-c-one-lorentz-structure-two-blocks-and-one-untouched-index`
- `the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase`
- `the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus`
- `the-primordial-potential-one-symmetric-minimum-above-m-c`
- `the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source`
- `the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third`
- `five-quartics-and-three-cubics-above-m-c-what-a-four-by-four-matrix-admits`
- `the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact`
- `the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants`
- `the-audit-above-m-c-every-constant-against-every-piece`
- `the-complete-action-of-the-primordial-model-the-integral-of-the-density`
- `the-lagrangian-and-the-primordial-model`
- `the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling`
- `the-lagrangian-and-the-scalar-matrix-one-field-one-commutator-four-quartics`
- `the-su4-action-of-the-relativistic-quantum-case-eleven-pmeft-rows-at-the-traceless-vacuum-and-three-scalar-masses`
- `the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop`
- `the-truncated-field-equations-above-m-c-two-second-order-systems-one-first-order-pair-and-the-ghost-the-tower-would-add`

### Shard 4.2 — 51 articles, lines 52 to 102

- `the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact`
- `the-primordial-force-law-and-the-two-wong-terms`
- `the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen`
- `the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit`
- `the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen`
- `the-fermion-connection-vertex-in-the-quartet-basis-the-fifteen-read-on-the-sixteen`
- `lsz-at-the-matrix-rung-fifteen-constraints-and-why-amputation-and-the-mass-shell-do-not-commute`
- `three-diagrams-of-the-primordial-model-the-kaon-the-proton-chain-and-a-gluon-exchange`
- `the-adiabatic-quantum-apparatus-above-m-vr-the-semiclassical-propagator-and-the-eikonal-phase-shift`
- `the-quantum-apparatus-of-the-mean-field-one-saddle-one-fluctuation-operator-and-the-propagator-at-shifted-masses`
- `the-quantum-apparatus-of-the-large-coupling-a-gas-with-no-running-and-no-sixteen-leg-vertex-at-dimension-four`
- `the-primordial-coupling`
- `no-confinement-above-m-c`
- `the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion`
- `the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components`
- `the-su4-instanton-a-matrix-transcription-outside-the-algebra`
- `the-self-dual-field-equations-above-m-c-the-bpst-transcription-and-the-sixteen-collective-coordinates`
- `su4-fluid-equations-from-the-primordial-action`
- `the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays`
- `the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic`
- `the-truncated-fluid-above-m-c-the-second-order-flow-and-the-korteweg-stress-the-tower-would-add`
- `the-dilute-instanton-gas-above-m-c-no-condensate-a-quantised-helicity-and-a-trace-that-stays-zero`
- `the-primordial-fluid-thermodynamics-above-m-c-four-label-pressures-one-trace-and-the-temperature-the-action-does-not-supply`
- `the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description`
- `the-tree-level-thermodynamics-above-m-c-a-gas-that-is-exact-and-four-corrections-that-are-not-rows`
- `the-adiabatic-thermodynamics-above-m-c-a-phase-that-supplies-the-chemical-potential-and-a-transport-that-is-not-entropy`
- `the-truncated-thermodynamics-above-m-c-an-equation-of-state-that-stops-and-a-surface-tension-the-ledger-declares-and-does-not-compute`
- `the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill`
- `the-mean-field-thermodynamics-above-m-c-two-densities-one-surface-and-a-determinacy-that-fails-at-one-quarter`
- `the-large-coupling-thermodynamics-above-m-c-a-dust-of-units-and-why-the-pressure-is-zero-and-not-negative`
- `the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities`
- `the-particular-cases-above-m-c-one-constant-inside-a-row-fourteen-rows-and-the-difference-from-a-regime`
- `the-one-error-bar-the-phase-cannot-own`
- `the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses`
- `the-tree-level-quantum-apparatus-above-m-vr-seven-vertices-sixteen-scalar-propagators-and-no-loop-to-use-them-in`
- `epsilon-is-one-over-gamma-beta-the-corner-that-prints-another-corner-s-number`
- `the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase`
- `the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact`
- `the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence`
- `the-quantum-apparatus-of-the-truncated-theory-the-bands-vertices-and-the-towers-missing-inverse-lambda`
- `the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n`
- `the-mean-field-gap-equation-above-m-c-a-trivial-saddle-by-symmetry-and-two-self-energies-at-order-one-over-n`
- `a-bound-is-not-an-error-bar-the-weight-above-strong-coupling`
- `the-large-coupling-action-above-m-c-the-euclidean-weight-sixteen-moduli-and-an-angle-that-rotates-away`
- `two-thresholds-in-one-row-the-decoupling-limit-above-m-vr`
- `the-only-ratio-the-phase-owns`
- `the-phase-has-a-screening-length-after-all`
- `the-limit-the-one-computed-number-lives-in`
- `forty-six-of-sixty-two-why-v-over-c-has-nothing-to-slow-down`
- `thirteen-refusals-thirteen-counts`
- `the-static-corner-used-and-never-named`

## Category 5 — Primordial Model Force-Free, 27 articles, 1 shard

**Thirteen of the forty entries in this menu section are the parent's,** already on shards 4.1 and 4.2 and excluded here: the SU(4) premise, the content, the census, the complete Lagrangian, the force law, the generating functional, the effective action, the coupling, no-confinement, the one-loop potential, BRST, the informational sector, the particular cases. **Do not migrate them from this shard.**

### Shard 5.1 — 27 articles, lines 1 to 27

- `origin-of-the-model-the-force-free-value`
- `the-fields-and-admissible-terms-of-the-case-with-no-force`
- `the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation`
- `the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems`
- `the-solutions-of-the-case-with-no-force`
- `the-applications-of-the-case-with-no-force`
- `the-force-on-a-trajectory-in-the-case-with-no-force`
- `the-promotion-of-the-case-with-no-force`
- `the-chain-of-the-case-with-no-force`
- `the-feynman-rules-at-g-four-zero-two-vertex-types-fifteen-free-ghosts-and-no-ward-identity`
- `the-regulator-and-the-subtraction-of-the-case-with-no-force`
- `the-one-loop-coefficient-of-the-case-with-no-force`
- `what-the-coefficient-is-for-in-the-case-with-no-force`
- `the-effective-theory-of-the-case-with-no-force`
- `anomalies-and-anomaly-cancellation`
- `the-gauge-identity-the-anomaly-and-the-axioms-of-the-case-with-no-force`
- `the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities`
- `the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered`
- `the-informational-sector-in-the-case-with-no-force`
- `origin-of-the-model-the-de-gauging`
- `the-neighbouring-objects-of-the-case-with-no-force`
- `the-particular-cases-of-the-case-with-no-force-the-coupling-branch-and-its-four-leaves`
- `the-improvement-was-on-the-wrong-background`
- `the-gauge-loop-is-absent-not-small`
- `the-corner-that-was-made-of-the-coupling`
- `the-fugacity-that-varies-nothing`
- `the-bound-that-becomes-zero`

## Category 6 — Primordial Model Traceless-Yukawa, 26 articles, 1 shard

### Shard 6.1 — 26 articles, lines 1 to 26

- `origin-of-the-model-the-traceless-yukawa-value`
- `the-fields-and-admissible-terms-of-the-traceless-yukawa-case`
- `the-density-and-the-action-of-the-traceless-yukawa-case`
- `the-field-equation-of-the-traceless-yukawa-case`
- `the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter`
- `the-applications-of-the-traceless-yukawa-case`
- `the-force-on-a-trajectory-in-the-traceless-yukawa-case`
- `the-promotion-of-the-traceless-yukawa-case`
- `the-chain-of-the-traceless-yukawa-case`
- `the-diagram-and-the-cross-section-of-the-traceless-yukawa-case`
- `the-regulator-and-the-subtraction-of-the-traceless-yukawa-case`
- `the-one-loop-coefficient-of-the-traceless-yukawa-case`
- `what-the-coefficient-is-for-in-the-traceless-yukawa-case`
- `the-effective-theory-of-the-traceless-yukawa-case`
- `the-gauge-identity-the-anomaly-and-the-axioms-of-the-traceless-yukawa-case`
- `the-fluid-equations-of-the-traceless-yukawa-case`
- `the-thermodynamics-of-the-traceless-yukawa-case`
- `the-informational-sector-in-the-traceless-yukawa-case`
- `the-neighbouring-objects-of-the-traceless-yukawa-case`
- `the-particular-cases-of-the-traceless-yukawa-case`
- `the-deleted-row-is-invisible-where-the-numbers-are-taken`
- `not-a-correction-a-term`
- `the-radius-that-moves-with-the-trace`
- `the-potential-the-row-never-entered`
- `the-spectrum-that-does-not-translate`
- `independent-at-every-order`

## Category 7 — Primordial Model Massless-Traceless, 32 articles, 1 shard

### Shard 7.1 — 32 articles, lines 1 to 32

- `origin-of-the-model-the-massless-traceless-value`
- `the-fields-and-admissible-terms-of-the-massless-traceless-case`
- `the-density-and-the-action-of-the-massless-traceless-case`
- `the-field-equation-of-the-massless-traceless-case`
- `the-solutions-of-the-massless-traceless-case`
- `the-applications-of-the-massless-traceless-case`
- `the-force-on-a-trajectory-in-the-massless-traceless-case`
- `the-promotion-of-the-massless-traceless-case`
- `the-chain-of-the-massless-traceless-case`
- `the-diagram-and-the-cross-section-of-the-massless-traceless-case`
- `the-regulator-and-the-subtraction-of-the-massless-traceless-case`
- `the-one-loop-coefficient-of-the-massless-traceless-case`
- `what-the-coefficient-is-for-in-the-massless-traceless-case`
- `the-effective-theory-of-the-massless-traceless-case`
- `the-gauge-identity-the-anomaly-and-the-axioms-of-the-massless-traceless-case`
- `the-fluid-equations-of-the-massless-traceless-case`
- `the-thermodynamics-of-the-massless-traceless-case`
- `the-informational-sector-in-the-massless-traceless-case`
- `the-neighbouring-objects-of-the-massless-traceless-case`
- `the-particular-cases-of-the-massless-traceless-case-the-deletion-lattice-and-the-point-not-limit-rule`
- `the-classical-limit-keeps-the-spectrum-and-loses-the-condensate`
- `the-error-bar-is-the-loops-not-the-deletions`
- `a-remainder-becomes-a-cause`
- `the-corner-that-lost-its-length`
- `nine-marginal-and-one-relevant`
- `two-thresholds-become-one`
- `the-corner-the-case-already-is`
- `the-screening-length-without-the-regime`
- `the-limit-with-no-small-parameter-at-the-vacuum`
- `sixty-one-of-sixty-two`
- `six-corners-carry-a-mass-and-no-two-die-alike`
- `three-corners-never-mention-a-mass`

## Category 8 — Primordial Model Massless-Scalar, 30 articles, 1 shard

### Shard 8.1 — 30 articles, lines 1 to 30

- `origin-of-the-model-the-massless-scalar-value`
- `the-fields-and-admissible-terms-of-the-massless-scalar-case`
- `the-density-and-the-action-of-the-massless-scalar-case`
- `the-field-equation-of-the-massless-scalar-case`
- `the-solutions-of-the-massless-scalar-case`
- `the-applications-of-the-massless-scalar-case`
- `the-force-on-a-trajectory-in-the-massless-scalar-case`
- `the-promotion-of-the-massless-scalar-case`
- `the-chain-of-the-massless-scalar-case`
- `the-diagram-and-the-cross-section-of-the-massless-scalar-case`
- `the-regulator-and-the-subtraction-of-the-massless-scalar-case`
- `the-one-loop-coefficient-of-the-massless-scalar-case`
- `what-the-coefficient-is-for-in-the-massless-scalar-case`
- `the-effective-theory-of-the-massless-scalar-case`
- `the-gauge-identity-the-anomaly-and-the-axioms-of-the-massless-scalar-case`
- `the-fluid-equations-of-the-massless-scalar-case`
- `the-thermodynamics-of-the-massless-scalar-case`
- `the-informational-sector-in-the-massless-scalar-case`
- `the-neighbouring-objects-of-the-massless-scalar-case`
- `the-particular-cases-of-the-massless-scalar-case-the-scalar-branch-the-corners-and-the-scale-invariant-points`
- `the-corner-that-restores-the-symmetry-the-case-exists-to-break`
- `nothing-at-tree-level-to-approximate`
- `one-point-eight-five-per-cent-of-nothing`
- `the-length-that-exists-only-because-of-the-loop`
- `nine-marginal-and-no-relevant`
- `the-transmutation-that-is-not-the-instanton`
- `zero-over-zero`
- `no-temperature-can-fail-the-inequality`
- `the-limit-that-fails-where-the-answer-is-least-determined`
- `sixty-two-of-sixty-two`

## Category 9 — Primordial Model Degenerate-Scalar, 29 articles

### Shard 9.1 — 29 articles, lines 1 to 29

- `origin-of-the-model-the-degenerate-scalar-value`
- `the-fields-and-admissible-terms-of-the-degenerate-scalar-case`
- `the-density-and-the-action-of-the-degenerate-scalar-case`
- `the-field-equation-of-the-degenerate-scalar-case`
- `the-solutions-of-the-degenerate-scalar-case`
- `the-applications-of-the-degenerate-scalar-case`
- `the-force-on-a-trajectory-in-the-degenerate-scalar-case`
- `the-promotion-of-the-degenerate-scalar-case`
- `the-chain-of-the-degenerate-scalar-case`
- `the-diagram-and-the-cross-section-of-the-degenerate-scalar-case`
- `the-regulator-and-the-subtraction-of-the-degenerate-scalar-case`
- `the-one-loop-coefficient-of-the-degenerate-scalar-case`
- `what-the-coefficient-is-for-in-the-degenerate-scalar-case`
- `the-effective-theory-of-the-degenerate-scalar-case`
- `the-gauge-identity-the-anomaly-and-the-axioms-of-the-degenerate-scalar-case`
- `the-fluid-equations-of-the-degenerate-scalar-case`
- `the-thermodynamics-of-the-degenerate-scalar-case`
- `the-informational-sector-in-the-degenerate-scalar-case`
- `the-neighbouring-objects-of-the-degenerate-scalar-case`
- `the-particular-cases-of-the-degenerate-scalar-case-the-scalar-branch-the-corners-and-the-point-not-limit-rule`
- `the-corner-that-cannot-see-what-decides-its-question`
- `one-number-two-objects`
- `the-corner-that-prints-one-number-sixteen-times`
- `the-relevant-operator-the-ceiling-left-standing`
- `the-source-that-is-largest-where-the-formula-fails`
- `the-sign-the-loop-supplies`
- `the-corner-that-is-exactly-one`
- `the-parameter-the-answer-splits`
- `the-count-that-answers-to-one-row`

## Category 10 — Primordial Model No-Scalar, 29 articles

### Shard 10.1 — 29 articles, lines 1 to 29

- `origin-of-the-model-the-no-scalar-value`
- `the-fields-and-admissible-terms-of-the-no-scalar-case`
- `the-density-and-the-action-of-the-no-scalar-case`
- `the-field-equation-of-the-no-scalar-case`
- `the-solutions-of-the-no-scalar-case`
- `the-applications-of-the-no-scalar-case`
- `the-force-on-a-trajectory-in-the-no-scalar-case`
- `the-promotion-of-the-no-scalar-case`
- `the-chain-of-the-no-scalar-case`
- `the-diagram-and-the-cross-section-of-the-no-scalar-case`
- `the-regulator-and-the-subtraction-of-the-no-scalar-case`
- `the-one-loop-coefficient-of-the-no-scalar-case`
- `what-the-coefficient-is-for-in-the-no-scalar-case`
- `the-effective-theory-of-the-no-scalar-case`
- `the-gauge-identity-the-anomaly-and-the-axioms-of-the-no-scalar-case`
- `the-fluid-equations-of-the-no-scalar-case`
- `the-thermodynamics-of-the-no-scalar-case`
- `the-informational-sector-in-the-no-scalar-case`
- `the-neighbouring-objects-of-the-no-scalar-case`
- `the-particular-cases-of-the-no-scalar-case-pure-yang-mills-the-free-layer-the-chiral-limit-and-the-theta-zero-case`
- `the-case-whose-dynamics-is-classical-and-whose-scale-is-not`
- `the-instanton-that-survives-as-a-solution-and-not-as-a-weight`
- `the-denominator-is-imported`
- `the-ceiling-that-coincides-with-the-lagrangian`
- `the-three-expansions-the-case-does-not-have`
- `the-scale-generated-outside-the-case`
- `the-case-that-decouples-and-cannot-name-it`
- `the-ratio-with-no-operands`
- `the-count-that-the-loop-cannot-change`

**Shards 9.1 and 10.1 go to one agent,** 58 articles, the two cases in sequence: the degenerate scalar and the case with no scalar. They are the last two case studies of the primordial model and they share an author's notation; one agent keeps the ratio choices consistent between them.

## Category 11 — Standard Model Force-Free, 53 articles, 1 shard

**One of the fifty-four entries in this section is cited from elsewhere,** `origin-of-the-model-the-de-gauging`, which also appears in Category 6 and is on shard 6.1. It is excluded here.

### Shard 11.1 — 53 articles, lines 1 to 53

- `a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first`
- `the-fields-and-admissible-terms-of-the-free-layer`
- `the-symmetry-group-su1-of-the-force-free-case`
- `the-density-and-the-action-of-the-free-layer`
- `the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon`
- `the-force-free-trajectory-the-guidance-equation-with-no-connection`
- `the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics`
- `the-free-fields-second-quantisation-the-field-operator-and-the-fock-space`
- `the-chain-of-the-free-layer-the-gaussian-functional-and-the-four-propagators`
- `the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section`
- `the-free-regulator-the-vacuum-energy-and-the-casimir-difference`
- `the-zero-coefficient-why-the-free-layer-has-no-beta-function`
- `no-running-what-the-free-layer-cannot-measure`
- `the-free-effective-theory-the-leading-term-and-the-interaction-sized-error`
- `the-free-gauge-structure-invariance-without-a-vertex`
- `the-free-fluids-three-charts-and-no-source`
- `the-free-fluids-vector-chart-vorticity-stress-and-the-absent-source`
- `the-free-gases-three-statistics-and-one-temperature`
- `the-free-thermal-field-the-matsubara-modes-and-the-thermal-propagator`
- `the-free-entropy-current-local-thermal-equilibrium-without-collisions`
- `the-informational-sector-in-the-force-free-layer-one-carrier-no-charge-and-the-cut`
- `wave-particle-duality-and-the-fourier-transform`
- `wave-particle-duality-and-the-count-of-degrees-of-freedom`
- `wave-particle-duality-and-the-three-positions-of-one-zero`
- `wave-particle-duality-and-the-weight-of-a-level-set`
- `the-differentiable-field-one-primary-equation-and-the-linear-sector`
- `the-three-wavenumbers-of-a-particle`
- `the-biquaternion-dalembertian-and-its-greens-functions`
- `helicity-in-biquaternionic-form`
- `conformal-invariance-and-the-massless-limit-in-biquaternionic-form`
- `the-free-components-maxwell-proca-dirac-and-klein-gordon`
- `the-first-neglected-term-is-a-constant-what-a-free-theory-s-loop-expansion-leaves`
- `the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory`
- `the-classical-limit-does-not-make-fermions-commute-grassmann-numbers-and-twelve-dirac-fields`
- `the-collapse-of-the-fock-space-one-history-in-place-of-a-superposition`
- `foldy-wouthuysen-without-a-field-the-four-terms-that-survive-and-the-three-that-do-not`
- `the-spin-that-does-not-precess-bmt-with-no-field`
- `the-corner-with-no-theory-side-number-v-squared-over-four-and-nothing-else`
- `the-galilean-limit-of-a-dirac-field-is-the-levy-leblond-field`
- `the-nine-masses-and-the-one-ratio-which-carrier-obeys-the-corner`
- `nine-carriers-without-a-wavelength-why-the-corner-cannot-be-stated-for-the-photon-and-the-gluons`
- `the-ray-limit-of-a-free-field-is-exact-for-a-plane-wave-and-wrong-by-epsilon-for-a-packet`
- `the-eikonal-phase-of-a-free-propagator-a-line-and-not-a-path-ordered-matrix`
- `interference-without-a-force-what-the-corner-deletes-and-what-survives-it`
- `the-constraint-that-cannot-be-imposed-g-squared-n-fixed-at-g-equals-zero`
- `wick-s-theorem-is-the-master-field-factorisation-at-large-n-without-a-diagram`
- `what-the-counting-counts-when-there-is-nothing-to-count-one-third-and-no-diagrams`
- `the-many-colour-limit-as-a-case-three-copies-of-every-quark-and-not-a-limit-of-anything`
- `why-there-is-no-thomas-half-a-composite-corner-needs-an-acceleration`
- `four-corners-on-four-coordinates-the-only-category-without-a-composite`
- `the-cut-the-couplings-were-doing-why-dimension-six-survives-the-ray-and-not-the-census`
- `decoupling-without-a-distance-the-corner-that-became-the-premise`
- `a-corner-needs-a-coupling-one-over-alpha-to-infinity-where-alpha-equals-zero`

## Category 12 — Quantum Chromodynamics, 58 articles, 1 shard

### Shard 12.1 — 58 articles, lines 1 to 58

- `origin-of-the-model-the-strong-projection-and-the-colour-wall`
- `the-fields-and-admissible-terms-of-qcd-the-octet-the-triplet-and-the-dimension-four-list`
- `the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term`
- `the-field-equation-of-qcd-the-yang-mills-equation-with-a-colour-current`
- `the-solutions-of-qcd-instantons-the-theta-vacuum-and-the-solitons`
- `the-applications-of-qcd-the-parton-model-jets-and-hadron-structure`
- `the-force-on-a-trajectory-in-qcd-the-wong-equation-and-the-limit-of-the-probe`
- `the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost`
- `the-chain-of-qcd-the-generating-functional-the-colour-trace-and-the-cross-section`
- `the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes`
- `the-regulator-and-the-subtraction-of-qcd-the-lattice-the-slavnov-taylor-identity-and-the-gribov-question`
- `the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient`
- `what-the-coefficient-is-for-in-qcd-the-running-the-scale-and-the-content-meter`
- `the-effective-theory-of-qcd-chiral-perturbation-theory-the-derivative-cut-and-the-matching-at-the-qcd-scale`
- `the-gauge-identity-the-anomaly-and-the-axioms-of-qcd`
- `the-qcd-fluid-the-gluon-quark-and-condensate-charts-and-the-multi-fluid-rule`
- `the-qcd-thermodynamics-the-quark-gluon-plasma-the-confinement-transition-and-the-equation-of-state`
- `the-informational-sector-in-qcd-confinement-the-loss-of-partonic-information-and-the-singlet-algebra`
- `the-neighbouring-objects-of-qcd-the-enlarged-carrier-the-octonions-and-the-primordial-su-4`
- `fermion-doubling-and-the-nielsen-ninomiya-theorem-in-biquaternionic-form`
- `dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form`
- `anyons-and-braid-statistics-in-biquaternionic-form`
- `the-gauss-linking-number-is-parity-odd-a-nonzero-link-cannot-be-cp-invariant`
- `the-particular-cases-of-qcd-pure-yang-mills-the-chiral-limit-and-heavy-quarks`
- `the-sixteenfold-weight-alpha-s-over-pi-and-the-worst-classical-limit-in-the-corpus`
- `asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder`
- `the-classical-limit-that-is-not-free-gluon-self-coupling-at-tree-order`
- `the-angle-the-classical-limit-cannot-see-why-theta-is-a-total-derivative-until-the-loop`
- `the-dimension-six-operator-count-tr-f-cubed-and-its-siblings`
- `the-quark-loop-is-the-whole-difference-what-quenching-removes-from-the-coefficient`
- `the-corner-whose-expansion-parameter-is-another-corner-s-v-against-alpha-s`
- `colour-coulomb-c-f-equals-four-thirds-and-the-potential-that-sets-the-tower`
- `four-coefficients-and-one-casimir-the-nrqcd-table-for-a-coloured-carrier`
- `why-the-top-quark-has-no-velocity-limit-a-lifetime-against-a-binding-energy`
- `the-hyperfine-splitting-as-a-corner-only-number-three-point-six-nine-two-times-ten-to-the-minus-twenty-one-and-the-scaling-that-fails`
- `the-octet-is-repulsive-plus-one-sixth-against-minus-four-thirds`
- `the-ledger-of-two-collapses-in-a-non-abelian-theory-terms-that-survive-and-charges-that-precess`
- `wong-s-equation-as-the-thomas-half-s-non-abelian-twin`
- `static-chromo-coulomb-exact-at-zeroth-order-and-wrong-at-first`
- `the-factor-of-two-survives-and-the-coefficient-does-not`
- `the-undamped-colour-plasmon-and-the-eight-directions-it-oscillates-in`
- `electric-screening-without-magnetic-screening-the-corner-s-one-classical-length`
- `two-ratios-and-neither-is-z-alpha-the-photon-and-the-parton-in-one-corner`
- `alpha-s-log-one-over-x-the-remainder-that-grows-with-the-energy`
- `the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three`
- `the-glauber-gluon-the-mode-the-corner-keeps-and-the-coulomb-one-it-drops`
- `colour-transparency-why-the-singlet-exponentiates-and-the-octet-does-not`
- `the-planar-limit-and-the-two-small-parameters-at-n-equals-three`
- `the-ozi-rule-a-theorem-at-n-equals-infinity-and-a-rule-at-n-equals-three`
- `the-baryon-as-n-quarks-why-only-one-mass-grows`
- `the-eta-prime-and-the-anomaly-s-one-over-n-the-ninth-goldstone-that-is-heavy`
- `what-the-planar-limit-does-not-do-confinement-at-n-equals-three`
- `dimensional-transmutation-makes-two-coordinates-one`
- `the-weight-and-the-ambiguity-the-instanton-against-the-renormalon`
- `the-three-substitutes-and-none-general-symmetry-lattice-and-large-n`
- `confinement-is-a-statement-about-the-spectrum-not-a-term-of-the-density`
- `the-chiral-condensate-an-order-parameter-the-corner-produces-and-cannot-compute`
- `why-the-angle-is-a-parameter-and-not-a-corner`

## Category 13 — Quantum Electrodynamics, 96 articles, 1 shard

### Shard 13.1 — 96 articles, lines 1 to 96

- `electromagnetism-as-a-particular-case-of-the-smeft-lagrangian-the-projection-the-decoupling-and-the-boundary-of-the-category`
- `the-fields-and-admissible-terms-of-electrodynamics`
- `the-photon-as-the-unbroken-mixture`
- `the-field-strength-biquaternion-and-its-invariants`
- `exercise-duality-rotation-and-the-riemann-silberstein-vector`
- `the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list`
- `the-completeness-of-the-abelian-list-why-no-other-dimension-four-piece-exists`
- `the-density-and-the-action-of-electrodynamics`
- `exercise-the-electromagnetic-energy-momentum-tensor`
- `the-complete-action-of-electrodynamics-the-integral-of-the-density`
- `the-noether-current-and-the-traceless-stress-tensor-of-electrodynamics`
- `the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint`
- `maxwells-equations-in-the-biquaternionic-formulation`
- `the-time-harmonic-maxwell-operator-and-the-quaternionic-cauchy-integral`
- `the-parabolic-dirac-operator-and-the-fourier-reformulation-of-maxwells-equations`
- `the-cokernel-of-maxwells-symbol-charge-conservation-and-the-second-condition-on-the-cone`
- `the-lorentz-force-in-biquaternion-form`
- `exercise-the-electromagnetic-field-of-a-moving-charge`
- `exercise-the-electromagnetic-field-of-a-uniformly-moving-charge`
- `the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space`
- `the-photon-in-biquaternionic-form`
- `the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations`
- `the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section`
- `the-generating-functional-of-electrodynamics-the-source-the-vacuum-subtraction-and-the-taylor-expansion`
- `the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse`
- `the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes`
- `the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation`
- `crossing-in-electrodynamics-one-amplitude-four-processes`
- `the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function`
- `the-vector-ward-identity-and-why-the-charge-is-not-renormalised`
- `the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running`
- `the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling`
- `what-the-one-loop-coefficient-is-for-in-electrodynamics`
- `the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background`
- `electromagnetism-in-media-the-local-complex-structure-at-work`
- `the-effective-optical-metric-of-the-local-complex-structure`
- `exercise-plane-wave-propagation-in-a-medium`
- `maxwells-equations-in-chiral-media-the-quaternionic-reformulation`
- `scattering-for-the-quaternionic-dirac-operator-the-lippmann-schwinger-equation-the-radiation-condition-and-faddeevs-greens-function`
- `the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics`
- `local-transformations-of-the-first-and-second-kind-in-biquaternionic-form`
- `the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart`
- `the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule`
- `the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace`
- `the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature`
- `the-informational-sector-in-electrodynamics-the-relativistic-qubit-the-non-copy-reduction-and-frame-dependence`
- `maxwells-theory-on-non-commutative-spaces-and-quaternions`
- `nonlinear-maxwell-equations-in-biquaternionic-form`
- `the-electro-gravimagnetic-field-and-the-magnetic-charge-mass-hypothesis`
- `harmonic-elementary-particles-and-the-periodic-system-of-atoms`
- `the-ether-and-photons-in-the-electro-gravimagnetic-programme`
- `subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form`
- `the-complex-potential-of-a-self-dual-maxwell-field`
- `null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free`
- `the-boost-of-an-electromagnetic-plane-wave-as-a-rotation-and-a-dilation`
- `shock-electromagnetic-waves`
- `radiation-from-accelerated-charges-in-biquaternionic-form`
- `exercise-the-retarded-potentials-and-the-greens-function`
- `the-complex-displaced-singularity-and-the-circle-electron`
- `the-direction-the-remainder-grows-alpha-over-pi-at-the-electron-mass-and-at-m-z`
- `the-four-component-spinor-without-pair-production-what-the-classical-cut-keeps-and-what-it-only-deletes`
- `the-deleted-f-four-tower-euler-heisenberg-as-the-only-piece-the-classical-limit-removes`
- `the-empty-coefficients-no-beta-no-anomaly-and-a-charge-that-does-not-run`
- `the-rayleigh-jeans-failure-equipartition-unbounded-modes-and-the-photon-gas-the-corner-cannot-have`
- `radiation-reaction-without-h-the-runaway-and-pre-acceleration-the-quantisation-does-not-cure`
- `the-classical-electron-radius-and-the-compton-wavelength-two-lengths-the-corner-cannot-reconcile`
- `the-lagrangian-and-the-proca-equation-in-the-non-quantum-limit`
- `four-coefficients-at-the-electron-mass-c-f-c-d-c-s-and-the-contact-term`
- `the-positron-returned-as-a-coefficient-what-the-antiparticle-costs-when-it-is-integrated-out`
- `three-orders-of-one-expansion-darwin-spin-orbit-and-the-magnetic-moment`
- `the-lamb-shift-in-three-terms-uehling-minus-three-point-six-four-eight-seven-times-ten-to-the-minus-thirty-six-vertex-plus-one-point-three-seven-four-four-times-ten-to-the-minus-thirty-four-and-the-sign-of-the-total`
- `the-lamb-log-the-scaling-z-alpha-to-the-fifth-and-the-beta-inherited-unchanged`
- `the-anomaly-the-corner-cannot-compute-a-triangle-that-needs-the-deleted-antiparticle`
- `positronium-the-bound-state-of-the-pair-the-corner-integrated-out`
- `the-proton-radius-a-length-the-corner-cannot-supply-and-the-precision-it-caps`
- `the-cutoff-at-m-e-the-positron-threshold-as-the-corners-own-error-bar`
- `the-zeeman-and-stark-effects-in-biquaternionic-form`
- `the-aharonov-casher-effect-in-biquaternionic-form`
- `the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case`
- `landau-levels-in-biquaternionic-form`
- `the-ledger-of-two-collapses-which-two-of-the-four-terms-survive`
- `the-darwin-lagrangian-the-exact-inverse-c-squared-current-current-term-and-its-z-alpha-squared-error`
- `ampere-without-maxwells-addition-infinite-signal-speed-and-the-equation-it-changes`
- `the-plasma-frequency-the-corners-one-collective-mode-and-the-radiation-it-cannot-have`
- `debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length`
- `two-ratios-that-are-not-one-the-wavelength-ratio-of-the-photon-and-the-compton-wavelength-of-the-electron`
- `the-coulomb-phase-exact-in-z-alpha-the-eikonal-that-reproduces-rutherford`
- `the-ladder-and-the-cancelling-log-the-eikonal-as-exponentiated-exchange`
- `the-spin-along-the-ray-bmt-and-the-coincidence-of-the-two-ratios-on-a-massive-carrier`
- `bloch-nordsieck-at-one-loop-the-double-log-the-corner-produces`
- `lambda-equals-the-electron-mass-against-the-projections-m-w-two-cuts-that-must-not-be-confused`
- `the-two-cuts-order-the-derivative-cut-before-epsilon-and-the-anomaly-it-buys`
- `matching-the-electron-out-the-wilson-coefficients-at-inverse-m`
- `the-box-behind-the-four-photon-vertex-six-diagrams-contracted-to-one`
- `dimension-six-four-fermion-operators-allowed-f-cubed-forbidden`
- `the-photon-gas-at-dimension-eight-alpha-squared-t-over-m-e-to-the-fourth-and-the-casimir-coefficient`

## Category 14 — Gravity and Cosmology, 47 articles, 1 shard

### Shard 14.1 — 47 articles, lines 1 to 47

- `curved-spacetime-and-the-biquaternion-framework`
- `the-gram-matrix-as-the-only-metric`
- `the-two-sided-derivative-and-the-star-eigenvalue`
- `the-curved-dirac-operator-and-its-square`
- `torsion-contorsion-and-the-spin-connection-in-biquaternionic-form`
- `linearized-gravity-in-biquaternionic-form`
- `the-lagrangian-and-linearised-gravity`
- `gravitational-waves-in-biquaternionic-form`
- `the-kerr-schild-sub-class-and-the-vacuum-wave`
- `newman-penrose-and-general-relativity-the-equivalence-that-is-a-change-of-basis`
- `the-newman-penrose-formalism-in-biquaternionic-form`
- `the-twelve-spin-coefficients-in-the-null-tetrad`
- `the-five-weyl-scalars-ten-real-components-one-quartic`
- `the-gap`
- `the-einstein-field-equations-in-the-biquaternion-framework-the-linearised-dictionary-and-the-non-linear-gap`
- `the-exact-gravitational-action-the-functional-the-boundary-term-and-the-variation`
- `extrinsic-curvature-on-a-frame`
- `power-counting-on-a-frame`
- `the-variation-in-frame-letters`
- `gravitation-as-curvature`
- `quantum-gravity-in-the-biquaternion-framework-the-two-sided-obstruction-and-the-modular-temperature`
- `matter-into-the-frame-the-variation-that-defines-the-source`
- `the-scalar-sector-on-a-frame`
- `the-maxwell-sector-on-a-frame`
- `the-dirac-sector-on-a-frame`
- `minimal-coupling-and-the-total-action-with-the-primordial-model`
- `minimal-coupling-and-the-total-action-with-the-standard-model`
- `minimal-coupling-at-one-loop-the-primordial-model-on-a-frame-the-curvature-potential-and-the-vacuum-energy`
- `minimal-coupling-at-one-loop-the-standard-model-on-a-frame-the-running-vacuum-and-the-trace`
- `conservation-as-a-consequence`
- `the-newtonian-limit-closing-the-chain`
- `horizons-without-a-global-structure`
- `black-hole-thermodynamics-in-biquaternionic-form`
- `hawking-radiation-in-biquaternionic-form`
- `curved-spacetime-kms-and-modular-flow`
- `the-unruh-effect-in-biquaternionic-form`
- `the-bisognano-wichmann-theorem-under-the-biquaternion-framework`
- `the-modular-hamiltonian-and-the-first-law-of-entanglement-in-biquaternionic-form`
- `cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source`
- `flrw-in-the-frame-route`
- `an-external-construction-of-space-from-quaternionic-spinors`
- `the-biquaternion-basis-of-a-unified-field-fibre-bundle`
- `the-weyl-curvature-hypothesis-and-twistor-space-as-the-arena`
- `the-null-congruences-generated-by-a-complex-eikonal-and-the-fields-they-carry`
- `the-algebrodynamical-programme-nonlinear-cauchy-riemann-conditions-self-quantized-charge-and-induced-causal-geometry`

## Category 15 — Standard Model, 202 articles, 4 shards

**One of the two hundred and three entries is excluded.** `origin-of-the-model-the-de-gauging` is a citation of the article carried by Category 6 and is on shard 6.1. The fresh list is 202, in menu order, split into four.

### Shard 15.1 — 51 articles, lines 1 to 51

- `the-centraliser-the-complement-and-the-index-dimension-and-rank`
- `the-symmetric-diagonal-frame-of-the-fifteen`
- `the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks`
- `the-scalar-content-one-matrix-and-ten-survivors`
- `the-charge-theorem-the-sextet-cannot-be-recomposed-into-the-weak-pair`
- `charge-quantisation-from-the-fourth-line-one-trace-one-third`
- `six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound`
- `rank-five-from-three-the-weak-factors-as-a-condensate-index`
- `the-rank-five-stage-the-left-right-group-at-m-vr-its-zero-width-and-the-scalar-census-it-costs`
- `matching-at-m-c`
- `the-one-coupling-that-returns-the-standard-model`
- `gauge-groups-at-each-energy-interval-of-the-biquaternion-model`
- `the-symmetry-group-su3-of-the-strong-force`
- `instantons-and-solitons-in-biquaternionic-form`
- `the-adhm-construction-and-biquaternion-instanton-data`
- `the-semiclassical-expansion-and-the-instanton-gas-in-biquaternionic-form`
- `the-theta-parameter-and-strong-cp-in-biquaternionic-form`
- `electric-magnetic-duality-and-the-modular-group-in-biquaternionic-form`
- `quantum-chromodynamics-as-the-residual-of-su4`
- `the-theta-vacuum-in-biquaternionic-form`
- `the-gluon-an-octet-outside-the-biquaternion-algebra`
- `the-eight-axf-matrices-of-the-gluons-in-detail-every-matrix-every-gluon-its-entries-its-spectrum-and-its-fate`
- `the-three-lines-in-su3-a-coordinate-label-on-the-eight-not-a-charge`
- `the-spin-charge-hilbert-space-and-the-su3-supermultiplets-in-biquaternionic-form`
- `su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form`
- `confinement-and-the-loss-of-partonic-information-in-biquaternionic-form`
- `the-symmetry-group-su2l-times-u1y-of-the-electroweak-force`
- `the-fourth-generator-the-abelian-factor-on-the-ladder`
- `the-electroweak-symmetry-group-and-the-hypercharge-assignment`
- `the-weinberg-angle-and-the-three-neutral-states`
- `the-electroweak-pair-in-the-biquaternion-framework-the-quotient-and-the-parity-lock`
- `su2l-times-su2r-two-sides-six-generators-one-group`
- `electroweak-theory-in-the-biquaternion-framework-the-u2-reach-and-the-chiral-wall`
- `the-extension-of-the-central-phase-the-centre-bounds-the-symmetry-group`
- `representation-is-a-function-of-spin`
- `the-connection-carrier-of-the-material-sector-why-the-action-is-one-sided`
- `electroweak-precision-observables-the-oblique-parameters-s-t-u`
- `custodial-symmetry-and-the-rho-parameter`
- `fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem`
- `the-weak-sector-below-m-c-three-neutrals-of-rank-two-a-charged-pair-and-rho-equals-one`
- `chiral-fermions-in-the-biquaternion-framework`
- `the-neutrino-and-majorana-fermions-in-biquaternionic-form`
- `the-higgs-mechanism-as-an-erasure-of-information-in-biquaternionic-form`
- `the-data-boundary`
- `the-standard-model-content-quantum-numbers-and-the-nineteen-parameters`
- `the-census-rule-dimension-four-residual-invariance-and-one-canonical-term-per-field`
- `the-completeness-of-the-list-why-no-other-dimension-four-piece-exists`
- `the-broken-phase-content-twelve-gauge-fields-one-scalar-twelve-species-in-twenty-four-fields`
- `the-coefficients-the-list-carries-eighteen-constants-and-the-one-that-multiplies-no-piece`
- `nineteen-and-nineteen-the-parameter-count-before-and-after-the-rotation`
- `the-unitary-gauge-image-the-lineage-of-every-piece-and-where-the-three-goldstones-went`

### Shard 15.2 — 51 articles, lines 52 to 102

- `the-quantum-numbers-below-the-restructuring-the-strong-group-b-l-weak-isospin-and-the-electric-charge`
- `the-algebras-of-the-two-sectors-the-strong-group-on-three-dimensions-weak-isospin-on-two-the-photon-on-one`
- `addition-of-angular-momenta-and-clebsch-gordan-coefficients-in-biquaternionic-form`
- `the-wigner-eckart-theorem-and-tensor-operators-in-biquaternionic-form`
- `the-jordan-wigner-transformation-in-biquaternionic-form`
- `the-broken-vacuum-the-matrix-direction-id-the-negative-minimum-and-the-classical-source`
- `the-mass-matrix-of-the-fifteen-connections`
- `the-four-field-strengths-one-kinetic-piece-per-gauge-field`
- `the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices`
- `the-two-vector-masses-proca-as-the-representative-of-the-condensate`
- `the-twelve-fermion-kinetic-pieces-nine-massive-species-three-neutrinos-and-their-currents`
- `the-nine-dirac-masses-and-the-tenth-the-minimal-model-omits`
- `the-higgs-kinetic-and-mass-pieces-and-the-tadpole-condition-that-fixes-v`
- `the-replacement-of-the-derivative-five-blocks-and-nothing-else`
- `the-qcd-piece-eight-generators-three-colours-one-coupling`
- `the-qed-piece-one-charge-matrix-and-the-charge-table-it-fixes`
- `the-charged-current-piece-two-terms-one-ckm-matrix-one-purely-left-vertex`
- `the-neutral-current-piece-two-coefficient-tables-and-the-two-zeros-that-are-not-the-same`
- `the-connection-below-the-restructuring`
- `the-hvv-pieces-two-mass-term-normalisations-two-couplings-and-the-photon-that-does-not-appear`
- `the-higgs-self-pieces-two-couplings-and-one-quartic`
- `the-hff-pieces-nine-couplings-fixed-by-nine-masses`
- `the-complete-lagrangian-density-of-the-standard-model`
- `the-complete-action-of-the-standard-model-the-integral-of-the-density`
- `the-lagrangian-and-the-central-scalar-field`
- `the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields`
- `the-nonlinear-sigma-model-in-biquaternionic-form`
- `the-skyrme-model-and-the-topological-baryon-in-biquaternionic-form`
- `the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form`
- `the-w-and-z-bosons-in-biquaternionic-form`
- `the-stueckelberg-mechanism-in-biquaternionic-form`
- `the-majorana-equation-in-biquaternionic-form`
- `the-higgs-mechanism-in-biquaternionic-form`
- `electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses`
- `goldstones-theorem-in-biquaternionic-form`
- `the-strong-force-on-a-trajectory-the-chromatic-wong-equation-and-the-precession-of-colour`
- `the-weak-force-in-biquaternionic-form`
- `the-generating-functional-of-the-standard-model-sources-fixing-the-ghosts-and-the-angle`
- `the-connected-functional-of-the-standard-model-the-propagator-table-and-the-tree-level-amplitude`
- `the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form`
- `lattice-connection-theory-and-the-biquaternion-path-integral`
- `continuum-yang-mills-without-a-measure-correlations-reconstruction-and-the-subsequential-limit`
- `wilson-loops-in-biquaternionic-form`
- `the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter`
- `the-parton-model-and-deep-inelastic-scattering`
- `jets-the-qcd-cross-section-and-the-infrared-structure`
- `the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form`
- `the-neutron-in-biquaternionic-form`
- `hadron-structure-from-qcd-the-bound-state-problem`
- `the-proton-in-biquaternionic-form`
- `the-seesaw-mechanism-and-majorana-mass-in-biquaternionic-form`

### Shard 15.3 — 50 articles, lines 103 to 152

- `the-electric-dipole-moment-and-the-biquaternion-anti-hermitian-structure`
- `the-ckm-matrix-and-cp-violation-in-biquaternionic-form`
- `the-pmns-matrix-and-lepton-mixing`
- `meson-mixing-rare-decays-and-the-unitarity-triangle-as-a-closure-test`
- `the-subtraction-and-the-nineteen-parameters-what-the-counterterms-do-not-add`
- `asymptotic-freedom-and-the-running-of-the-strong-coupling`
- `the-coefficient-at-work-the-strong-running-the-landau-pole-and-the-content-meter`
- `the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion`
- `the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form`
- `the-loop-induced-pieces-the-tree-level-census-omits`
- `what-the-list-omits-ghosts-the-theta-term-neutrino-mass-and-gravity`
- `the-threshold-scales`
- `the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop`
- `the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model`
- `the-fujikawa-method-and-the-path-integral-anomaly-in-biquaternionic-form`
- `the-su3-block-fluid-of-the-chiral-condensate-three-densities-eight-vorticities-and-six-constraints`
- `the-electroweak-fluid-of-the-scalar-doublet-one-modulus-three-goldstone-directions-and-four-vorticities`
- `the-strong-sector-thermodynamics-the-block-chart-the-trace-anomaly-and-the-free-energy-that-waits`
- `the-electroweak-sector-thermodynamics-the-doublet-chart-the-two-charges-and-the-free-energy-the-sector-does-not-write`
- `the-particular-cases-in-the-primordial-phase-and-what-the-standard-model-adds`
- `the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case`
- `the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon`
- `the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules`
- `the-lagrangian-and-the-nonlinear-sigma-model`
- `the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant`
- `the-lagrangian-and-the-skyrme-model`
- `the-lagrangian-and-the-axion`
- `the-lagrangian-and-the-w-and-z-bosons`
- `the-lagrangian-and-the-weak-force`
- `the-lagrangian-and-the-stueckelberg-mechanism`
- `the-lagrangian-and-the-electroweak-theory`
- `the-lagrangian-and-the-higgs-field`
- `two-couplings-one-corner-alpha-s-over-pi-sets-every-mixed-budget`
- `the-corner-s-error-bar-is-its-best-measurement-a-e-equals-alpha-over-two-pi`
- `every-resonance-is-infinitely-narrow-the-width-the-corner-deletes`
- `relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-loop-cut-alone-the-amplitude-that-varies-slowly-and-the-ledger-that-does-not-move`
- `relativistic-mechanics-from-the-dirac-wave`
- `the-null-four-momentum`
- `the-non-quantum-limit-of-the-biquaternion-model`
- `the-quantum-apparatus-of-a-non-quantum-vector-field-the-greens-function-without-a-loop`
- `the-classical-spin-one-fluid-the-proca-current-the-stiff-equation-of-state-and-the-constraint`
- `the-classical-spin-one-thermodynamics-a-stress-without-a-state`
- `the-lagrangian-and-the-dirac-equation-in-the-non-quantum-limit`
- `the-dirac-equation-in-the-non-quantum-limit`
- `the-quantum-apparatus-of-a-non-quantum-spinor-a-classical-propagator-and-no-fermi-sea`
- `the-classical-spin-half-fluid-continuity-the-lorentz-force-and-the-bmt-spin-transport`
- `the-klein-gordon-equation-in-the-non-quantum-limit`
- `the-quantum-apparatus-of-a-non-quantum-scalar-the-greens-function-of-irrotational-dust`
- `the-corner-the-parameters-cannot-price-z-alpha-squared-is-hydrogen-s`
- `the-threshold-at-three-point-three-four-times-ten-to-the-minus-twenty-three-the-corner-s-edge-is-a-particle-threshold`

### Shard 15.4 — 50 articles, lines 153 to 202

- `the-muon-at-gamma-equals-twenty-nine-point-three-one-coordinate-two-verdicts`
- `spin-1-2-quantum-physics-in-biquaternionic-form`
- `exercise-spin-precession-in-a-magnetic-field`
- `the-stern-gerlach-experiment-in-biquaternionic-form`
- `magnetic-resonance-and-rabi-oscillations-in-biquaternionic-form`
- `spin-squeezing-and-the-tavis-cummings-model-in-biquaternionic-form`
- `the-lagrangian-and-the-schrodinger-equation`
- `the-schrodinger-equation-in-biquaternionic-form`
- `the-schrodinger-equation-in-biquaternionic-polar-variables`
- `the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-form`
- `the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form`
- `the-free-particle-and-wave-packets-in-biquaternionic-form`
- `the-harmonic-oscillator-in-biquaternionic-form`
- `one-dimensional-scattering-in-biquaternionic-form`
- `the-unstable-state-and-the-complex-energy-pole-in-biquaternionic-form`
- `the-coulomb-path-integral-and-the-duru-kleinert-transformation-in-biquaternionic-form`
- `the-lagrangian-and-the-pauli-equation`
- `the-term-nobody-adds-alpha-over-pi-times-z-alpha-squared-is-the-size-of-the-lamb-shift`
- `two-second-order-forms-from-one-dirac-equation-where-the-half-comes-from`
- `nine-carriers-have-a-thomas-half-and-three-do-not-the-corner-that-needs-a-rest-frame`
- `non-relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-double-cut-the-thomas-half-and-the-corner-everything-falls-into`
- `the-schrodinger-equation-in-the-non-quantum-limit`
- `the-non-quantum-limit-of-the-action-principle-and-the-lagrangian`
- `similitudes-between-the-poisson-bracket-and-the-quantum-commutator`
- `hannays-angles-and-the-classical-geometric-phase-in-biquaternionic-form`
- `the-quantum-apparatus-of-a-classical-elastic-solid-normal-modes-without-quanta`
- `the-elastic-displacement-field-in-a-classical-solid-three-polarizations-at-two-speeds`
- `the-galilean-vector-fluid-the-displacement-rate-as-a-velocity-the-strain-as-a-stress-and-the-two-speeds`
- `the-galilean-spin-one-thermodynamics-kinematics-that-enters-no-gibbs-relation`
- `the-quantum-apparatus-of-a-classical-magnetic-moment-precession-without-a-path-integral`
- `larmor-precession-and-the-classical-magnetic-moment-in-biquaternionic-form`
- `the-einstein-de-haas-and-barnett-effects-in-biquaternionic-form`
- `the-galilean-spin-half-thermodynamics-the-intrinsic-moment-and-the-only-thermal-law-the-band-owns`
- `the-quantum-apparatus-of-classical-mechanics-the-action-without-an-amplitude`
- `the-classical-free-particle-and-inertial-frames-in-biquaternionic-form`
- `the-classical-harmonic-oscillator-and-the-two-sector-structure-in-biquaternionic-form`
- `the-central-scalar-limit-of-classical-mechanics-in-biquaternionic-form`
- `central-forces-and-the-classical-kepler-problem-in-biquaternionic-form`
- `the-classical-coulomb-problem-and-its-hidden-so4-symmetry-in-biquaternionic-form`
- `the-foucault-pendulum-and-classical-holonomy-in-biquaternionic-form`
- `z-alpha-is-two-things-at-once-curvature-and-velocity-equal-only-in-a-coulomb-problem`
- `the-eikonal-of-four-carriers-one-phase-and-three-transport-rules`
- `the-fringe-spacing-is-epsilon-read-on-a-bench-lambda-l-over-d-and-the-corner-s-edge`
- `bohr-sommerfeld-survives-twice-the-two-actions-whose-expansion-terminates`
- `fifty-nine-and-one-what-the-cut-removes-and-what-it-cannot-bound`
- `matching-is-one-computation-read-twice-why-the-tower-adds-no-parameter`
- `fermi-s-constant-the-dimension-six-coefficient-that-became-a-parameter`
- `entanglement-at-one-over-n-to-zero-what-the-fluid-keeps-and-the-field-loses`
- `the-fluid-carries-no-colour-why-the-large-n-limit-forgets-the-index`
- `three-is-not-an-approximation-the-only-count-no-experiment-can-move`

