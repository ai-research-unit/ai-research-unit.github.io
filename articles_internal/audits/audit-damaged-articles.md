# __Repairing the Overbolded Articles: The Five Operations, the Bold That Stays, and the Hundred and Thirty-One Files__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **Planned and measured, not executed.** The damage is counted and the files are listed in §8; no article has been repaired. The numbers: 131 files, 611 874 words, 10 604 bold spans.

*What the file is for.* It repairs one fault, proliferation of bold, without touching the physics. It fixes what earns bold, the five operations that remove the rest, the order of the batch, and the eleven checks that accept a repaired file.

*The reader's contract, in five lines.*

1. **The fault is proliferation, not bold.** Bold stays and marks four things: a definition, the one result a section proves, a no-go, a sign or an inequality.
2. **One reader, one article.** No script edits an article; a script measures, and its measurement is the acceptance test.
3. **The opener goes and the sentence beneath it stays word for word.** The bolded sentence summarises the sentence under it, and the sentence under it is the better prose.
4. **No partial pass.** An article left at $8$ per cent bold with its announcements in place is not half repaired.
5. **Three of the eleven checks guard against silent loss**: the numeric multiset, the word band of $-10$ to $0$ per cent, and a named replacement for every deleted sentence.

## Introduction

The fault is proliferation, not bold. A healthy article in this corpus carries bold for a definition, for the result a section exists to prove, for a no-go, for a sign. A damaged article carries bold on the first sentence of nearly every paragraph, so the emphasis marks nothing.

The repair keeps bold and removes the proliferation. It does not aim at zero. The target is the profile the corpus already has in its undamaged files.

The pass is manual. One reader, one article, reading and removing. No script edits an article. A script measures, and its measurement is the acceptance test.

## 1. What the Two Numbers Show

Two measurements are taken on one file. The bold share is the characters inside a bold span, after the title line, divided by the characters of the rest of the file. The title line is excluded because the corpus template renders it bold by construction. The opener share is the number of prose paragraphs beginning with a bold span, divided by the number of prose paragraphs.

The $540$ undamaged physics articles and the $131$ damaged ones separate on both numbers.

| Group | Articles | Bold share, median | Paragraphs opening bolded |
|---|---|---|---|
| Undamaged | $540$ | $3.6$ per cent | $0.4$ per cent |
| Damaged | $131$ | $10$ to $63$ per cent | $73$ to $95$ per cent |

The distribution over all $672$ files:

| Bold share | Articles |
|---|---|
| $0$ | $6$ |
| $0$–$2$ per cent | $138$ |
| $2$–$5$ per cent | $285$ |
| $5$–$10$ per cent | $112$ |
| $10$–$15$ per cent | $55$ |
| $15$–$20$ per cent | $53$ |
| $20$–$30$ per cent | $22$ |
| above $30$ per cent | $1$ |

The opener share is the number that names the damage. High bold with a low opener share is an article that emphasises too much. High bold with a high opener share is an article built out of announcements, and that is what the $131$ files are.

The $10\,604$ spans of the damaged set, by position:

| Position | Count |
|---|---|
| full bolded sentence at the head of a paragraph | $5\,344$ |
| short bolded label at the head of a paragraph | $1\,883$ |
| span inside a sentence | $3\,377$ |

The mass of the damage is the first row. The article narrates its own findings before stating them.

## 2. What Earns Bold, and What Loses It

Bold stays on four things.

- A definition, at the point the section introduces it.
- The one result the section exists to prove.
- A no-go, a denial, or a statement of what is not claimed.
- A sign or an inequality the argument turns on.

Bold comes off everything else. The test is one question: does the span mark the single thing this paragraph or this section exists to establish? If the answer is no, the bold goes.

The resulting profile: a $5\,000$-word article ends with $5$ to $10$ spans, not $100$. Bold share $1$ to $4$ per cent of the body. At most one bolded paragraph opener in a `##` section, and none in the Introduction.

## 3. The Five Operations

| # | Operation | Applies to |
|---|---|---|
| 1 | Delete the bolded summary sentence, keep the sentence beneath it word for word | a paragraph opener the next sentence repeats |
| 2 | Remove the two asterisks only, keep the sentence | an opener that carries a fact the paragraph does not repeat |
| 3 | Remove the two asterisks only, keep the word | a span inside a sentence, unless it is a sign, an inequality or a denial |
| 4 | Repair the grammar the removal broke | a paragraph starting in lower case, an orphan fragment |
| 5 | Rewrite a pure-apparatus line in the author's own words | section numbering written as prose, a status line, a revision line |

Operation 1 is the bulk of the work and the delicate one. The bolded sentence summarises the sentence under it, and the sentence under it is the better prose. Deleting the summary loses nothing. Deleting the sentence under it loses the article.

An example, from `the-lagrangian-and-the-coupled-proca-equation-in-momentum-space`:

> **The second finding is that the constraint is a determination and not a residue.** The parent's coupled reading is explicit: on the coupled carrier the mass term does not break the local symmetry, so the constraint is imposed and not left over.

Repaired by operation 1:

> The parent's coupled reading is explicit: on the coupled carrier the mass term does not break the local symmetry, so the constraint is imposed and not left over.

A case for operation 2, where the bolded sentence is the only statement of its fact:

> **The constant $J_c$ is convention-dependent — it absorbs the normalisation of the phase, of the charge and of the density.**

The sentence stays. The asterisks come off.

Operation 5 is the only one that rewrites, and it rewrites apparatus only. "This entry carries I.10.as to I.10.bd." becomes a sentence naming those results, in the author's words. Physics is not reworded.

## 4. What the Pass Does Not Do

No sentence is reworded for style. No claim is reordered. No objection is added. No provenance sentence is removed. The word "framework" stays. The word "corpus" stays where it names the corpus. A pointer to the reader stays. A coupling statement outside its own article is not this pass's business. Triplication across body, notation table and summary is the author's arrangement.

No label becomes a `###` heading. The corpus holds $1\,883$ short bolded labels at paragraph heads, and turning them into headings builds a new article rather than repairing one.

No title is changed. The title line renders bold by construction and is excluded from every count in this file.

No partial pass. An article left at $8$ per cent bold with its announcements in place is not half repaired.

No git, no push, no deploy. The pass leaves the working tree modified and the author reads the diff.

## 5. The Procedure, One Article at a Time

Step 0. Print the path and the first heading, and check them against the request. Two articles in this corpus share a title and differ by one directory.

Step 1. Copy the file to a scratch directory outside the repository. Record on the copy: words, display blocks, table rows, the multiset of numeric tokens, the link count, the bold share, the opener share.

Step 2. Read the article once without editing.

Step 3. Walk the paragraphs in order and decide, span by span, which of the five operations applies. This is the only step that cannot be skipped or scripted.

Step 4. Apply the operations in file order.

Step 5. Run the acceptance test.

Step 6. Read the most-edited paragraphs once more for grammar.

Step 7. Record the row in the pass log: bold share before and after, spans deleted, spans kept with the reason each survivor kept its bold.

## 6. The Acceptance Test: Eleven Checks

| Check | Pass |
|---|---|
| bold share of the body | $1$ to $4$ per cent |
| bolded paragraph openers | at most one per `##` section, none in the Introduction |
| every surviving span | a definition, a key result, a no-go, or a sign |
| dollar-sign parity | even on every line |
| display blocks | equal to the copy |
| table rows | equal to the copy |
| numeric tokens | every token of the copy present, or its sentence named in the log |
| links | every target resolves |
| section skeleton | title, `## Introduction`, thematic sections, `## Summary`, `## Summary of Notation`, `## Further Reading` |
| word count | between $-10$ and $0$ per cent of the copy |
| deleted sentences | each has a named replacement, or carried nothing |

The word band is tighter than a cleaning pass because this pass deletes summary sentences, not arguments. A file that loses more than $10$ per cent has lost content.

The numeric check runs on the multiset of tokens, not on a total, because a substituted number and a deleted number both pass a total.

## 7. The Order of the Batch

By damage class, not by filename.

The pilot is `the-spin-one-anti-hermitian-subspace`: $63$ per cent bold, $9\,416$ words, $73$ per cent of paragraphs opening bolded, and a carrier introduction, so its voice sets the rest.

Then the series, where the files are near-clones and the first repair settles the pattern: the Proca group, the Dirac group, the Klein–Gordon group, the Schrödinger group, the non-quantum limits.

Then the fluid family, then thermodynamics and relativity, then the reading-and-algebra group.

The cost is a reading hour per $3\,000$ words, more for the first file of a series and less for the fifth.

## 8. The Files That Need the Pass

Every physics article whose body bold share is $10$ per cent or more: $131$ files, $611\,874$ words, $10\,604$ spans. Columns: bold share of body characters, spans, words, and paragraphs opening with a bold span over prose paragraphs.

Grouped by the `##` section of `physics.md`, ordered by the size of the group.

### Biquaternion Universe Relativistic Quantum Fluid Physics

| Article | Shelf | Bold | Spans | Words | Openers |
|---|---|---|---|---|---|
| `the-massless-fluid-where-the-label-and-value-charts-both-fail` | The Algebra of the Reading | 23.2% | 181 | 7122 | 90/106 |
| `the-charged-spin-one-fluid` | Particles of spin 1 and above | 21.1% | 121 | 6185 | 60/80 |
| `the-fourier-transform-and-the-charged-spin-half-fluid` | Particles of spin 1/2 | 18.7% | 46 | 2597 | 25/36 |
| `the-fourier-transform-and-the-charged-spin-one-fluid` | Particles of spin 1 and above | 18.7% | 45 | 2607 | 23/35 |
| `the-fourier-transform-and-the-spin-one-fluid` | Particles of spin 1 and above | 18.3% | 42 | 2339 | 23/35 |
| `the-charged-spin-half-fluid-charge-couples-to-the-lorentz-force-spin-does-not` | Particles of spin 1/2 | 17.9% | 100 | 6114 | 51/73 |
| `the-clebsch-potentials-and-the-rank-of-the-vorticity` | The Fluid Layer: Ordinary Fluid Physics | 17.2% | 53 | 3626 | 43/50 |
| `the-lagrangian-and-the-spin-half-fluid` | Particles of spin 1/2 | 16.9% | 72 | 3986 | 44/49 |
| `the-spin-one-fluid` | Particles of spin 1 and above | 16.9% | 109 | 7250 | 69/87 |
| `the-lagrangian-and-the-charged-spin-one-fluid` | Particles of spin 1 and above | 16.8% | 67 | 3140 | 40/52 |
| `the-fourier-transform-and-the-charged-spin-zero-fluid` | Particles of spin 0 | 16.4% | 32 | 2069 | 18/29 |
| `the-lagrangian-and-the-charged-spin-zero-fluid` | Particles of spin 0 | 16.4% | 62 | 3212 | 41/51 |
| `the-fourier-transform-and-the-spin-zero-fluid` | Particles of spin 0 | 16.4% | 42 | 2793 | 26/39 |
| `the-two-scales-of-the-field-the-proper-density-and-the-euclidean-size` | The Algebra of the Reading | 16.3% | 117 | 5545 | 68/97 |
| `the-fourier-transform-and-the-spin-half-fluid-one-mode-occupies-one-bracket-of-four` | Particles of spin 1/2 | 16.3% | 40 | 2547 | 24/37 |
| `the-lagrangian-and-the-charged-spin-half-fluid` | Particles of spin 1/2 | 16.1% | 66 | 3400 | 45/52 |
| `the-lagrangian-and-the-spin-one-fluid` | Particles of spin 1 and above | 15.9% | 66 | 3287 | 43/54 |
| `the-charged-spin-zero-fluid` | Particles of spin 0 | 15.3% | 85 | 5997 | 49/72 |
| `the-non-uniqueness-of-the-spin-half-fluid` | The Algebra of the Reading | 15.1% | 45 | 3262 | 41/46 |
| `the-fourier-transform-and-the-charged-schrodinger-fluid` | Particles of spin 0 | 15.0% | 40 | 2465 | 23/37 |
| `the-fourier-transform-and-the-schrodinger-fluid` | Particles of spin 0 | 14.2% | 47 | 3182 | 28/45 |
| `the-domain-of-the-polar-decomposition-invertible-elements-and-the-zero-divisor-cone` | The Algebra of the Reading | 14.1% | 46 | 3303 | 46/56 |
| `the-lagrangian-and-the-spin-zero-fluid` | Particles of spin 0 | 14.0% | 61 | 3415 | 41/56 |
| `the-lagrangian-and-the-charged-schrodinger-fluid` | Particles of spin 0 | 13.5% | 54 | 2991 | 37/46 |
| `the-fluid-wave-correspondence-which-constant-each-field-carries` | The Fluid Layer: Ordinary Fluid Physics | 13.0% | 47 | 4232 | 41/52 |
| `the-spin-zero-fluid` | Particles of spin 0 | 12.8% | 97 | 7462 | 75/91 |
| `the-sign-epsilon-and-the-rigidity-constraint-on-sigma-10` | The Algebra of the Reading | 12.4% | 42 | 3005 | 41/56 |
| `the-reverse-madelung-map-fluid-to-nonlinear-wave` | The Fluid Layer: Ordinary Fluid Physics | 12.3% | 50 | 4400 | 47/69 |
| `the-one-dimensional-reverse-map-characteristics-kdv-hopf` | The Fluid Layer: Ordinary Fluid Physics | 11.9% | 33 | 2385 | 27/44 |
| `spin-velocity-locking-on-the-degenerate-sector` | The Algebra of the Reading | 11.6% | 37 | 2906 | 34/48 |
| `the-spin-half-energy-momentum-tensor` | Particles of spin 1/2 | 11.3% | 53 | 4651 | 49/64 |
| `the-spin-half-fluid-and-the-takabayasi-correspondence` | Particles of spin 1/2 | 11.3% | 86 | 7156 | 72/85 |
| `superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map` | The Fluid Layer: Ordinary Fluid Physics | 10.7% | 30 | 2262 | 25/38 |
| `the-current-algebra` | The Algebra of the Reading | 10.6% | 42 | 3867 | 38/53 |
| `the-vorticity-form-and-the-irrotational-condition` | The Fluid Layer: Ordinary Fluid Physics | 10.6% | 28 | 2478 | 26/40 |
| `the-euler-and-continuity-equations-in-biquaternionic-form` | The Fluid Layer: Ordinary Fluid Physics | 10.1% | 35 | 3081 | 31/45 |
| `the-lagrangian-and-the-schrodinger-fluid` | Particles of spin 0 | 10.0% | 58 | 4012 | 43/60 |

### Biquaternion Universe Relativistic Quantum Theory

| Article | Shelf | Bold | Spans | Words | Openers |
|---|---|---|---|---|---|
| `the-fourier-transform-and-the-coupled-proca-equation-in-biquaternionic-form` | Particles of spin 1 and above | 27.4% | 96 | 3909 | 46/59 |
| `the-fourier-transform-and-the-coupled-proca-equation-in-biquaternionic-polar-variables` | Particles of spin 1 and above | 26.8% | 90 | 3938 | 42/51 |
| `the-path-integral-and-the-coupled-proca-equation-in-biquaternionic-polar-variables` | Particles of spin 1 and above | 24.8% | 76 | 3623 | 42/53 |
| `the-lagrangian-and-the-coupled-proca-equation-in-momentum-space` | Particles of spin 1 and above | 24.6% | 113 | 5044 | 63/77 |
| `the-fourier-transform-and-the-proca-equation-in-biquaternionic-polar-variables` | Particles of spin 1 and above | 23.8% | 81 | 4159 | 43/54 |
| `the-lagrangian-and-the-coupled-dirac-equation-in-momentum-space` | Particles of spin 1/2 | 23.3% | 144 | 6756 | 86/110 |
| `the-fourier-transform-and-the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables` | Particles of spin 0 | 23.1% | 64 | 3165 | 35/41 |
| `wave-particle-duality-and-the-three-positions-of-one-zero` | Particles of spin 1 and above | 23.0% | 139 | 7618 | 75/102 |
| `the-path-integral-and-the-proca-equation-in-biquaternionic-polar-variables` | Particles of spin 1 and above | 22.7% | 80 | 4086 | 46/61 |
| `the-lagrangian-and-the-proca-equation-in-momentum-space` | Particles of spin 1 and above | 22.3% | 100 | 4462 | 55/68 |
| `the-path-integral-and-the-coupled-proca-equation-in-biquaternionic-form` | Particles of spin 1 and above | 21.1% | 74 | 3646 | 39/58 |
| `the-fourier-transform-and-the-proca-equation-in-biquaternionic-form` | Particles of spin 1 and above | 20.5% | 80 | 4224 | 45/59 |
| `the-path-integral-and-the-proca-equation-in-biquaternionic-form` | Particles of spin 1 and above | 18.7% | 66 | 3802 | 46/65 |
| `the-lagrangian-and-the-coupled-klein-gordon-equation-in-momentum-space` | Particles of spin 0 | 18.2% | 97 | 5088 | 61/70 |
| `wave-particle-duality-and-the-weight-of-a-level-set` | Particles of spin 1 and above | 18.2% | 104 | 6769 | 67/74 |
| `wave-particle-duality-and-the-galilean-limit` | Particles of spin 1 and above | 17.5% | 103 | 7117 | 63/97 |
| `the-fourier-transform-and-the-klein-gordon-equation-in-biquaternionic-polar-variables` | Particles of spin 0 | 15.9% | 57 | 3191 | 40/45 |
| `the-fourier-transform-and-the-coupled-klein-gordon-equation-in-biquaternionic-form` | Particles of spin 0 | 15.4% | 72 | 4967 | 50/62 |
| `the-fourier-transform-and-the-klein-gordon-equation-in-biquaternionic-form` | Particles of spin 0 | 14.4% | 56 | 3452 | 41/48 |
| `the-path-integral-and-the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables` | Particles of spin 0 | 14.3% | 66 | 3619 | 36/49 |
| `the-fourier-transform-and-the-coupled-dirac-equation-in-biquaternionic-polar-variables` | Particles of spin 1/2 | 14.1% | 50 | 3303 | 37/42 |
| `the-lagrangian-and-the-dirac-equation-in-momentum-space` | Particles of spin 1/2 | 13.8% | 71 | 4257 | 52/66 |
| `the-path-integral-and-the-klein-gordon-equation-in-biquaternionic-polar-variables` | Particles of spin 0 | 13.6% | 70 | 4315 | 45/60 |
| `wave-particle-duality-and-the-count-of-degrees-of-freedom` | Particles of spin 1 and above | 13.4% | 92 | 5883 | 66/80 |
| `the-lagrangian-and-the-klein-gordon-equation-in-momentum-space` | Particles of spin 0 | 11.5% | 81 | 5290 | 67/75 |
| `the-fourier-transform-and-the-coupled-dirac-equation-in-biquaternionic-form` | Particles of spin 1/2 | 11.5% | 55 | 3890 | 43/50 |
| `the-path-integral-and-the-coupled-klein-gordon-equation-in-biquaternionic-form` | Particles of spin 0 | 11.4% | 60 | 3828 | 36/55 |
| `the-fourier-transform-and-the-dirac-equation-in-biquaternionic-form` | Particles of spin 1/2 | 11.2% | 37 | 3280 | 31/46 |
| `the-fourier-transform-and-the-dirac-equation-in-biquaternionic-polar-variables` | Particles of spin 1/2 | 10.9% | 36 | 2776 | 28/36 |
| `wave-particle-duality-and-charge-conservation` | Particles of spin 1 and above | 10.6% | 53 | 4458 | 47/81 |

### Biquaternion Universe Relativity

| Article | Shelf | Bold | Spans | Words | Openers |
|---|---|---|---|---|---|
| `the-spin-one-anti-hermitian-subspace` | The Biquaternion Universe and Its Objects | 63.3% | 113 | 9416 | 101/138 |
| `the-partition-two-invariants-and-four-regimes` | The Biquaternion Universe and Its Objects | 19.4% | 184 | 9126 | 184/184 |
| `the-wigner-rotation-in-a-single-state-and-in-a-traced-pair` | The Lorentz Transformation on the Informational Sector | 17.5% | 44 | 2636 | 30/35 |
| `the-vacuum-and-the-nilpotent-ladder` | The Biquaternion Universe and Its Objects | 17.3% | 196 | 10296 | 196/198 |
| `the-rest-frame-and-the-exceptional-point` | The Lorentz Transformation on the Material Sector | 16.7% | 199 | 10488 | 199/222 |
| `the-quadratic-map-and-the-singular-sets` | The Biquaternion Universe and Its Objects | 15.8% | 137 | 8405 | 70/109 |
| `curies-law-for-the-bloch-radius-expansion-error-and-saturation` | The Lorentz Transformation on the Informational Sector | 15.7% | 54 | 3028 | 37/42 |
| `inverse-temperature-as-a-rapidity` | The Lorentz Transformation on the Informational Sector | 15.4% | 65 | 4059 | 48/54 |
| `the-massless-regime` | The Lorentz Transformation on the Material Sector | 15.2% | 199 | 10760 | 197/226 |
| `the-k-norm-and-the-indefinite-structure` | The Biquaternion Universe and Its Objects | 15.2% | 158 | 11350 | 158/162 |
| `the-spectrum-and-the-two-modes` | The Biquaternion Universe and Its Objects | 14.8% | 116 | 6128 | 116/126 |
| `the-wigner-angle-of-two-boosts` | The Lorentz Transformation | 14.4% | 44 | 3248 | 35/42 |
| `idempotents-ideals-and-observables` | The Biquaternion Universe and Its Objects | 14.3% | 108 | 5245 | 105/113 |
| `the-n-norm-mass-angle-and-the-cone` | The Biquaternion Universe and Its Objects | 14.2% | 156 | 10002 | 148/157 |
| `impurity-in-a-boosted-frame` | The Lorentz Transformation on the Informational Sector | 14.2% | 51 | 3514 | 38/44 |
| `the-h-norm-amplitude-and-frame` | The Biquaternion Universe and Its Objects | 14.1% | 140 | 9197 | 138/150 |
| `the-region-of-mass-in-motion` | The Lorentz Transformation on the Material Sector | 13.9% | 178 | 10495 | 178/228 |
| `the-gibbs-path-is-not-a-group-orbit` | The Lorentz Transformation on the Informational Sector | 13.7% | 60 | 4616 | 51/58 |
| `four-vectors-and-the-interval` | The Lorentz Transformation on the Material Sector | 13.2% | 162 | 11645 | 162/180 |
| `bures-isometries-of-the-bloch-ball` | The Lorentz Transformation on the Informational Sector | 12.7% | 47 | 4455 | 42/50 |
| `the-four-products-composition-probability-causality-and-the-indefinite-form` | The Biquaternion Universe and Its Objects | 12.5% | 117 | 6981 | 109/119 |
| `wave-particle-duality-and-the-fourier-transform` | The Biquaternion Universe and Its Objects | 11.9% | 82 | 7310 | 75/88 |
| `the-lorentz-group-on-the-bloch-ball` | The Lorentz Transformation on the Informational Sector | 11.7% | 54 | 5294 | 49/56 |
| `the-modules-what-the-algebra-acts-on` | The Biquaternion Universe and Its Objects | 11.5% | 105 | 6129 | 105/120 |
| `states-observables-and-the-born-weight` | The Lorentz Transformation on the Informational Sector | 10.6% | 206 | 15270 | 190/235 |

### Biquaternion Universe Relativistic Quantum Thermodynamics

| Article | Shelf | Bold | Spans | Words | Openers |
|---|---|---|---|---|---|
| `causal-dissipative-fluid-physics-in-biquaternionic-form` | The Fluid at a Point, and Transport | 29.1% | 110 | 3776 | 56/59 |
| `spin-conservation-and-the-frenkel-condition` | The Fluid at a Point, and Transport | 27.3% | 109 | 4328 | 56/62 |
| `spin-fluid-physics-in-biquaternionic-form` | The Fluid at a Point, and Transport | 24.4% | 89 | 3857 | 43/55 |
| `the-two-fluid-model-in-biquaternionic-form` | The Fluid at a Point, and Transport | 24.4% | 116 | 4913 | 53/70 |
| `the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation` | The Ledger | 21.5% | 126 | 4923 | 63/69 |
| `the-local-thermal-state-of-a-fluid` | The Fluid at a Point, and Transport | 19.9% | 87 | 4743 | 44/59 |
| `the-local-entropy-current` | The Fluid at a Point, and Transport | 19.7% | 78 | 4229 | 41/54 |
| `equilibrium-partition-function-in-a-moving-frame` | Temperature and the State | 18.7% | 80 | 4625 | 37/56 |
| `the-equation-of-state-in-biquaternion-form` | The Fluid at a Point, and Transport | 18.2% | 84 | 4363 | 39/56 |
| `relativistic-wigner-function-and-quantum-kinetics` | Temperature and the State | 13.5% | 61 | 5125 | 42/64 |
| `the-wigner-function-in-biquaternionic-form` | Temperature and the State | 12.8% | 67 | 5149 | 40/66 |
| `curved-spacetime-kms-and-modular-flow` | Locality and the Modular Structure | 10.6% | 48 | 4365 | 33/47 |
| `covariant-local-equilibrium-and-tolman-temperature` | Locality and the Modular Structure | 10.2% | 59 | 5298 | 37/62 |

### Biquaternion Universe Non Relativistic Approximation of Quantum Theory

| Article | Shelf | Bold | Spans | Words | Openers |
|---|---|---|---|---|---|
| `the-fourier-transform-and-the-coupled-schrodinger-equation-in-biquaternionic-polar-variables` | Particles of spin 0 | 21.6% | 94 | 3171 | 54/61 |
| `the-fourier-transform-and-the-coupled-schrodinger-equation-in-biquaternionic-form` | Particles of spin 0 | 19.6% | 92 | 3333 | 54/63 |
| `the-lagrangian-and-the-coupled-schrodinger-equation-in-momentum-space` | Particles of spin 0 | 18.5% | 112 | 4021 | 67/78 |
| `the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-polar-variables` | Particles of spin 0 | 16.8% | 93 | 4096 | 62/72 |
| `the-lagrangian-and-the-schrodinger-equation-in-momentum-space` | Particles of spin 0 | 16.6% | 109 | 4523 | 71/84 |
| `the-lagrangian-and-the-coupled-schrodinger-equation-in-the-non-quantum-limit` | Particles of spin 0 | 15.5% | 76 | 3523 | 41/56 |
| `the-lagrangian-and-the-schrodinger-equation-in-the-non-quantum-limit` | Particles of spin 0 | 14.5% | 79 | 4094 | 51/66 |
| `the-coupled-schrodinger-equation-in-the-non-quantum-limit` | Particles of spin 0 | 14.3% | 49 | 2695 | 39/55 |
| `the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-form` | Particles of spin 0 | 14.0% | 70 | 3534 | 52/60 |
| `the-path-integral-and-the-coupled-schrodinger-equation-in-biquaternionic-polar-variables` | Particles of spin 0 | 14.0% | 49 | 2997 | 36/47 |
| `the-path-integral-and-the-coupled-schrodinger-equation-in-biquaternionic-form` | Particles of spin 0 | 12.0% | 42 | 3073 | 33/48 |
| `the-path-integral-and-the-schrodinger-equation-in-biquaternionic-polar-variables` | Particles of spin 0 | 11.8% | 46 | 3573 | 38/46 |
| `covariant-qubit-channels` | Focus on informational aspects | 11.1% | 42 | 3116 | 35/42 |

### Biquaternion Universe Relativistic Non Quantum Approximation

| Article | Shelf | Bold | Spans | Words | Openers |
|---|---|---|---|---|---|
| `the-proca-equation-in-the-non-quantum-limit` | Spin 1 and above origin: effects and non-quantum limits | 21.7% | 64 | 2400 | 35/48 |
| `the-coupled-proca-equation-in-the-non-quantum-limit` | Spin 1 and above origin: effects and non-quantum limits | 20.5% | 69 | 2282 | 39/44 |
| `the-coupled-dirac-equation-in-the-non-quantum-limit` | Spin ½ origin: effects and non-quantum limits | 19.8% | 66 | 2343 | 37/48 |
| `the-lagrangian-and-the-coupled-dirac-equation-in-the-non-quantum-limit` | Spin ½ origin: effects and non-quantum limits | 19.7% | 80 | 3171 | 39/45 |
| `the-lagrangian-and-the-proca-equation-in-the-non-quantum-limit` | Spin 1 and above origin: effects and non-quantum limits | 19.6% | 79 | 3135 | 42/54 |
| `the-lagrangian-and-the-coupled-proca-equation-in-the-non-quantum-limit` | Spin 1 and above origin: effects and non-quantum limits | 19.3% | 78 | 3057 | 41/53 |
| `the-dirac-equation-in-the-non-quantum-limit` | Spin ½ origin: effects and non-quantum limits | 18.9% | 81 | 3404 | 45/56 |
| `the-lagrangian-and-the-coupled-klein-gordon-equation-in-the-non-quantum-limit` | Spin 0 origin: effects and non-quantum limits | 18.4% | 88 | 3486 | 44/59 |
| `the-lagrangian-and-the-klein-gordon-equation-in-the-non-quantum-limit` | Spin 0 origin: effects and non-quantum limits | 17.9% | 88 | 3819 | 48/62 |
| `the-lagrangian-and-the-dirac-equation-in-the-non-quantum-limit` | Spin ½ origin: effects and non-quantum limits | 17.6% | 79 | 3555 | 42/55 |
| `the-coupled-klein-gordon-equation-in-the-non-quantum-limit` | Spin 0 origin: effects and non-quantum limits | 17.6% | 67 | 2641 | 43/58 |
| `the-klein-gordon-equation-in-the-non-quantum-limit` | Spin 0 origin: effects and non-quantum limits | 16.5% | 64 | 2895 | 43/55 |

### Biquaternion Universe

| Article | Shelf | Bold | Spans | Words | Openers |
|---|---|---|---|---|---|
| `the-mass-shell-and-the-scalar-part` | Structural & Algebraic Results | 16.0% | 53 | 2904 | 39/44 |

## Summary

**One fault, five operations, eleven checks.** Bold has multiplied, and the repair keeps it where it marks something and removes it everywhere else.

The fault is proliferation. Bold stays, and it marks four things: a definition, the one result a section proves, a no-go, a sign.

- Two numbers find the damage and test the repair. The bold share separates the $540$ undamaged files, at $3.6$ per cent, from the $131$ damaged ones, at $10$ to $63$. The opener share separates them further: $0.4$ per cent of paragraphs open bolded in a healthy article, $73$ to $95$ per cent in a damaged one.
- Five operations repair a file. Delete the bolded summary sentence and keep the sentence under it. Strip the asterisks from an opener that carries its own fact. Strip the asterisks from a word inside a sentence. Repair the grammar the removal broke. Rewrite a line of pure apparatus in the author's words.
- The pass is manual because the choice among the five is a reading decision, taken ten thousand times. A script measures; it never writes.
- The acceptance test is eleven checks, and three of them guard against silent loss: the numeric multiset, the word band of $-10$ to $0$ per cent, and the rule that every deleted sentence has a named replacement.
- The pilot is the worst file in the corpus, and the series follow, because near-clones let the first repair settle the pattern.

## Further Reading

- `audit-cleaning.md`. The sibling pass over single articles, and the list of workshop prose this pass does not touch.
- `audit-damaged-formulas.md`. The mechanical pass over broken mathematics, and why it still ends with a reading.
