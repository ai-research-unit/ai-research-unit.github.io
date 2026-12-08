# Dimensional sweep — slice 2 (token inventory)

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

Read-only inventory of the 44 articles of sweep slice 2. Checked against *Physics Units and the Original Planck Units* (§*The Physics Dimensions*, §*The Original Planck Units: The 1899 Set*, and the object table), *Common Elements Conventions* and *Migration Shards: Step One*. No article was edited.

**What counts as a real unit.** A `\mathrm{...}` token inside math whose content is a unit of measurement. A power written outside the braces belongs to the same token (`\mathrm{GeV}^{-2}` counts under `\mathrm{GeV}`); a power written inside is its own token (`\mathrm{GeV^{-2}}`). Shape A below (unit symbols written outside math, e.g. `$250$ TeV`) and shapes B–E are counted separately in §6, because they are not `\mathrm` tokens and the migration brief lists them as a separate sweep.

Screened: **1,964** `\mathrm{...}` occurrences in 44 files. Measured: **263** real units in **37** files, **125** unit-lookalike collisions, and 1,576 ordinary labels.

> The `_sweep-list-2.txt` file was removed from `articles_internal/audits/` by another process at 21:05 while this audit ran (the directory was rewritten). The 44 article files themselves are untouched — every one has mtime at or before 19:33, before the 20:58 extraction — so every count below was re-verified against the files as they stand. The 44 paths are listed in full in §3, which makes this report self-contained.

## 1. Totals table

| token | occurrences | files |
|---|---:|---:|
| `\mathrm{GeV}` | 43 | 16 |
| `\mathrm{MeV}` | 38 | 11 |
| `\mathrm{s}` | 37 | 2 |
| `\mathrm{TeV}` | 33 | 7 |
| `\mathrm{kg}` | 32 | 9 |
| `\mathrm{C\,m}` | 14 | 1 |
| `\mathrm{m}` | 14 | 8 |
| `\mathrm{GeV^{4}}` | 5 | 1 |
| `\mathrm{eV}` | 5 | 3 |
| `\mathrm{m^{-3}}` | 4 | 1 |
| `\mathrm{kg^2}` | 3 | 1 |
| `\mathrm{A\,m^{-2}}` | 2 | 1 |
| `\mathrm{C\,m^{-3}}` | 2 | 1 |
| `\mathrm{GeV^{-2}}` | 2 | 1 |
| `\mathrm{MeV^{2}}` | 2 | 1 |
| `\mathrm{V/m}` | 2 | 1 |
| `\mathrm{eV/T}` | 2 | 1 |
| `\mathrm{eV\,m}` | 2 | 2 |
| `\mathrm{fm}` | 2 | 2 |
| `\mathrm{m^{-1}}` | 2 | 2 |
| `\mathrm{m^{2}}` | 2 | 1 |
| `\mathrm{mm\,s^{-1}}` | 2 | 1 |
| `\mathrm{nb}` | 2 | 1 |
| `\mathrm{s^{-1}}` | 2 | 1 |
| `\mathrm{C/m}` | 1 | 1 |
| `\mathrm{MHz}` | 1 | 1 |
| `\mathrm{MeV\,fm}` | 1 | 1 |
| `\mathrm{MeV^{3}}` | 1 | 1 |
| `\mathrm{T}` | 1 | 1 |
| `\mathrm{TeV\,m}` | 1 | 1 |
| `\mathrm{Wb}` | 1 | 1 |
| `\mathrm{keV}` | 1 | 1 |
| `\mathrm{nm}` | 1 | 1 |
| **TOTAL** | **263** | **37 of 44** |

## 2. Collisions table

Every occurrence of a token whose content looks like a unit but is not one (125 rows). A subscript never carries a unit; these are symbols that share a letter with one.

| file:line | token | what it actually is |
|---|---|---|
| relativistic-mechanics-from-the-dirac-wave.md:135 | `\mathrm{F}` | Lorentz-force operator, not farad |
| reserved-letters-conventions.md:26 | `\mathrm{J}` | involution and orbit-map glyph, not joule |
| reserved-letters-conventions.md:26 | `\mathrm{H}` | Heaviside step, not henry |
| reserved-letters-conventions.md:126 | `\mathrm{J}` | involution and orbit-map glyph, not joule |
| reserved-letters-conventions.md:126 | `\mathrm{H}` | Heaviside step, not henry |
| squeezing-beyond-the-biquaternion-algebra.md:215 | `\mathrm{C}` | complex numbers $\mathbb{C}$ in $\mathrm{C}^{*}$-algebra (should be $\mathbb{C}$) |
| squeezing-beyond-the-biquaternion-algebra.md:215 | `\mathrm{C}` | complex numbers $\mathbb{C}$ in $\mathrm{C}^{*}$-algebra (should be $\mathbb{C}$) |
| squeezing-beyond-the-biquaternion-algebra.md:255 | `\mathrm{C}` | complex numbers $\mathbb{C}$ in $\mathrm{C}^{*}$-algebra (should be $\mathbb{C}$) |
| squeezing-beyond-the-biquaternion-algebra.md:305 | `\mathrm{C}` | complex numbers $\mathbb{C}$ in $\mathrm{C}^{*}$-algebra (should be $\mathbb{C}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:382 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:383 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:386 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:386 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:386 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:386 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:426 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:429 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:432 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:435 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:490 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:490 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:520 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:520 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:521 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:521 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:521 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md:522 | `\mathrm{m}` | magnetic charge / magnetic current subscript ($q_{\mathrm{m}}$, $J_{\Phi,\mathrm{m}}$) |
| superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md:56 | `\mathrm{s}` | sound-speed subscript ($c_{\mathrm{s}}$) |
| superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md:62 | `\mathrm{s}` | sound-speed subscript ($c_{\mathrm{s}}$) |
| superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md:125 | `\mathrm{s}` | sound-speed subscript ($c_{\mathrm{s}}$) |
| superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md:125 | `\mathrm{s}` | sound-speed subscript ($c_{\mathrm{s}}$) |
| superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md:145 | `\mathrm{s}` | sound-speed subscript ($c_{\mathrm{s}}$) |
| the-aharonov-casher-effect-in-biquaternionic-form.md:223 | `\mathrm{rad}` | radian, an angle |
| the-aharonov-casher-effect-in-biquaternionic-form.md:224 | `\mathrm{rad}` | radian, an angle |
| the-aharonov-casher-effect-in-biquaternionic-form.md:225 | `\mathrm{rad}` | radian, an angle |
| the-aharonov-casher-effect-in-biquaternionic-form.md:244 | `\mathrm{rad}` | radian, an angle |
| the-aharonov-casher-effect-in-biquaternionic-form.md:294 | `\mathrm{rad}` | radian, an angle |
| the-aharonov-casher-effect-in-biquaternionic-form.md:294 | `\mathrm{rad}` | radian, an angle |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:64 | `\mathrm{s}` | scalar-bath subscript ($T_{\mathrm{s}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:106 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:106 | `\mathrm{s}` | scalar-bath subscript ($T_{\mathrm{s}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:106 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:107 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:107 | `\mathrm{s}` | scalar-bath subscript ($T_{\mathrm{s}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:107 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:108 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:108 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:108 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:108 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:109 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:109 | `\mathrm{s}` | scalar-bath subscript ($T_{\mathrm{s}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:110 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:116 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:116 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:116 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:116 | `\mathrm{m}` | matter-bath subscript ($\varepsilon_{\mathrm{m}},p_{\mathrm{m}},w_{\mathrm{m}}$) |
| the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md:118 | `\mathrm{s}` | scalar-bath subscript ($T_{\mathrm{s}}$) |
| the-closed-time-path-action-one-action-on-two-branches.md:87 | `\mathrm{K}` | Keldysh kernel $K_{\mathrm{K}}$; conventions require $G_{\mathrm{Kel}}$ |
| the-closed-time-path-action-one-action-on-two-branches.md:90 | `\mathrm{K}` | Keldysh kernel $K_{\mathrm{K}}$; conventions require $G_{\mathrm{Kel}}$ |
| the-closed-time-path-action-one-action-on-two-branches.md:96 | `\mathrm{K}` | Keldysh kernel $K_{\mathrm{K}}$; conventions require $G_{\mathrm{Kel}}$ |
| the-closed-time-path-action-one-action-on-two-branches.md:102 | `\mathrm{K}` | Keldysh kernel $K_{\mathrm{K}}$; conventions require $G_{\mathrm{Kel}}$ |
| the-closed-time-path-action-one-action-on-two-branches.md:102 | `\mathrm{K}` | Keldysh kernel $K_{\mathrm{K}}$; conventions require $G_{\mathrm{Kel}}$ |
| the-closed-time-path-action-one-action-on-two-branches.md:164 | `\mathrm{K}` | Keldysh kernel $K_{\mathrm{K}}$; conventions require $G_{\mathrm{Kel}}$ |
| the-conformal-group-in-biquaternionic-form.md:198 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:206 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:206 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:208 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:208 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:214 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:218 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:218 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:222 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:223 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:227 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:227 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:231 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:233 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:234 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:244 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:244 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:244 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:246 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:246 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:246 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:248 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:249 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:249 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:251 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:251 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:251 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:251 | `\mathrm{I}` | map label $j(\mathrm{I}_s)$, not ampere |
| the-conformal-group-in-biquaternionic-form.md:261 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:261 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:263 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:263 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:263 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:344 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:344 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:344 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:356 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:356 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:356 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:357 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-conformal-group-in-biquaternionic-form.md:357 | `\mathrm{C}` | conformal chart label on $\tilde U_{\mathrm{C}}$, not coulomb |
| the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory.md:186 | `\mathrm{dB}` | de Broglie wavelength $\lambda_{\mathrm{dB}}$, not decibel |
| the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory.md:240 | `\mathrm{dB}` | de Broglie wavelength $\lambda_{\mathrm{dB}}$, not decibel |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:17 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:21 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:48 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:62 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:72 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:74 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:90 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:96 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:168 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md:173 | `\mathrm{P}` | Planck-mass subscript $M_{\mathrm{P}}$ |
| the-effective-optical-metric-of-the-local-complex-structure.md:26 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |
| the-effective-optical-metric-of-the-local-complex-structure.md:30 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |
| the-effective-optical-metric-of-the-local-complex-structure.md:72 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |
| the-effective-optical-metric-of-the-local-complex-structure.md:74 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |
| the-effective-optical-metric-of-the-local-complex-structure.md:116 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |
| the-effective-optical-metric-of-the-local-complex-structure.md:131 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |
| the-effective-optical-metric-of-the-local-complex-structure.md:133 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |
| the-effective-optical-metric-of-the-local-complex-structure.md:149 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |
| the-effective-optical-metric-of-the-local-complex-structure.md:150 | `\mathrm{J}` | Gordon-metric label $g_{\mathrm{J}}$, not joule |

### 2b. Units named in words in headings, table headers and captions

| location | kind | what it names |
|---|---|---|
| `the-duration-of-the-primordial-phase-...md:84` | **section heading** | "## Short in Seconds, Long in Its Own Units" — names **seconds** |
| `su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form.md:175` | table header | column header `$m_{\mathrm{exp}}$ (kg)` names **kg** |
| `the-corner-the-parameters-cannot-price-z-alpha-squared-is-hydrogen-s.md:69` | table header | header cell "relative to $13.6$ eV" names **eV** |
| `the-duration-of-the-primordial-phase-...md:103` | table header | header cell "ratio to $5.8\times10^{-18}\ \mathrm{s}$" carries `\mathrm{s}` (already in §1) |
| `six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.md:114` | table row | row label "in TeV", value "$2.5\times10^{2}$ TeV" (bare **TeV** outside math, §6-A) |
| `six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.md:258` | table cell | "the leptoquark energy, $4g_4 v_C$, in TeV" names **TeV** |

No figure caption names a unit. Four apparent heading matches are not units: "The Second Closure" and "Exact at Zeroth Order" (ordinals), "The Hertz potential" (a person's name), and "The Content Meter" (a counting device, not a metre).

## 3. Per-file table

| # | file | real units | tokens (count) | line numbers |
|---:|---|---:|---|---|
| 1 | relativistic-mechanics-from-the-dirac-wave.md | 4 | `\mathrm{m}`×2, `\mathrm{keV}`×1, `\mathrm{m^{-1}}`×1 | 149, 149, 149, 149 |
| 2 | relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-loop-cut-alone-the-amplitude-that-varies-slowly-and-the-ledger-that-does-not-move.md | 3 | `\mathrm{m}`×2, `\mathrm{MHz}`×1 | 101, 101, 156 |
| 3 | reserved-letters-conventions.md | 0 |  |  |
| 4 | six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.md | 8 | `\mathrm{TeV}`×7, `\mathrm{GeV}`×1 | 24, 113, 123, 129, 135, 177, 177, 221 |
| 5 | spin-fluid-physics-in-biquaternionic-form.md | 15 | `\mathrm{s}`×9, `\mathrm{MeV}`×6 | 99, 99, 99, 159, 159, 159, 159, 159, 159, 230, 230, 230, 232, 232, 232 |
| 6 | squeezing-beyond-the-biquaternion-algebra.md | 0 |  |  |
| 7 | static-chromo-coulomb-exact-at-zeroth-order-and-wrong-at-first.md | 2 | `\mathrm{GeV}`×1, `\mathrm{fm}`×1 | 46, 77 |
| 8 | su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form.md | 2 | `\mathrm{kg}`×2 | 192, 227 |
| 9 | subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md | 14 | `\mathrm{kg}`×14 | 389, 392, 400, 400, 400, 408, 417, 417, 417, 419, 419, 419, 419, 419 |
| 10 | superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md | 0 |  |  |
| 11 | the-aharonov-casher-effect-in-biquaternionic-form.md | 9 | `\mathrm{V/m}`×2, `\mathrm{eV/T}`×2, `\mathrm{m}`×2, `\mathrm{C/m}`×1, `\mathrm{TeV\,m}`×1, `\mathrm{eV\,m}`×1 | 221, 221, 223, 223, 223, 224, 225, 294, 294 |
| 12 | the-applications-of-qcd-the-parton-model-jets-and-hadron-structure.md | 12 | `\mathrm{MeV}`×12 | 72, 77, 204, 205, 233, 246, 246, 246, 247, 259, 302, 302 |
| 13 | the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form.md | 16 | `\mathrm{TeV}`×9, `\mathrm{kg}`×4, `\mathrm{kg^2}`×3 | 26, 26, 26, 152, 154, 160, 160, 163, 174, 177, 241, 241, 241, 264, 265, 269 |
| 14 | the-baryon-as-n-quarks-why-only-one-mass-grows.md | 3 | `\mathrm{GeV}`×2, `\mathrm{fm}`×1 | 26, 78, 78 |
| 15 | the-bound-that-becomes-zero.md | 3 | `\mathrm{GeV}`×3 | 102, 103, 104 |
| 16 | the-broken-vacuum-the-matrix-direction-id-the-negative-minimum-and-the-classical-source.md | 6 | `\mathrm{GeV^{4}}`×5, `\mathrm{GeV}`×1 | 161, 162, 303, 306, 330, 364 |
| 17 | the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md | 0 |  |  |
| 18 | the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.md | 4 | `\mathrm{GeV}`×2, `\mathrm{nb}`×2 | 241, 241, 293, 293 |
| 19 | the-charge-theorem-the-sextet-cannot-be-recomposed-into-the-weak-pair.md | 8 | `\mathrm{kg}`×5, `\mathrm{TeV}`×2, `\mathrm{GeV}`×1 | 23, 24, 177, 177, 182, 182, 187, 187 |
| 20 | the-chiral-condensate-an-order-parameter-the-corner-produces-and-cannot-compute.md | 7 | `\mathrm{GeV}`×5, `\mathrm{MeV}`×2 | 24, 25, 57, 59, 127, 128, 151 |
| 21 | the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.md | 8 | `\mathrm{kg}`×3, `\mathrm{GeV^{-2}}`×2, `\mathrm{MeV^{2}}`×2, `\mathrm{MeV^{3}}`×1 | 343, 344, 345, 346, 347, 347, 349, 503 |
| 22 | the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant.md | 1 | `\mathrm{kg}`×1 | 232 |
| 23 | the-classical-electron-radius-and-the-compton-wavelength-two-lengths-the-corner-cannot-reconcile.md | 3 | `\mathrm{m^{2}}`×2, `\mathrm{nm}`×1 | 142, 217, 218 |
| 24 | the-closed-time-path-action-one-action-on-two-branches.md | 0 |  |  |
| 25 | the-coefficient-at-work-the-strong-running-the-landau-pole-and-the-content-meter.md | 9 | `\mathrm{MeV}`×5, `\mathrm{GeV}`×3, `\mathrm{TeV}`×1 | 24, 24, 26, 26, 52, 52, 52, 52, 74 |
| 26 | the-conformal-group-in-biquaternionic-form.md | 0 |  |  |
| 27 | the-corner-that-was-made-of-the-coupling.md | 2 | `\mathrm{TeV}`×1, `\mathrm{m}`×1 | 50, 50 |
| 28 | the-corner-the-parameters-cannot-price-z-alpha-squared-is-hydrogen-s.md | 5 | `\mathrm{eV}`×3, `\mathrm{MeV}`×2 | 24, 26, 26, 105, 105 |
| 29 | the-corner-whose-expansion-parameter-is-another-corner-s-v-against-alpha-s.md | 2 | `\mathrm{GeV}`×2 | 16, 32 |
| 30 | the-corner-with-no-theory-side-number-v-squared-over-four-and-nothing-else.md | 1 | `\mathrm{eV}`×1 | 22 |
| 31 | the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.md | 17 | `\mathrm{m^{-3}}`×4, `\mathrm{A\,m^{-2}}`×2, `\mathrm{C\,m^{-3}}`×2, `\mathrm{MeV}`×2, `\mathrm{m}`×2, `\mathrm{mm\,s^{-1}}`×2, `\mathrm{s^{-1}}`×2, `\mathrm{Wb}`×1 | 92, 93, 170, 179, 179, 244, 263, 263, 264, 266, 303, 303, 305, 305, 309, 313, 313 |
| 32 | the-cutoff-at-m-e-the-positron-threshold-as-the-corners-own-error-bar.md | 3 | `\mathrm{MeV}`×1, `\mathrm{m}`×1, `\mathrm{m^{-1}}`×1 | 22, 24, 189 |
| 33 | the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.md | 1 | `\mathrm{eV}`×1 | 236 |
| 34 | the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory.md | 2 | `\mathrm{MeV\,fm}`×1, `\mathrm{m}`×1 | 85, 87 |
| 35 | the-dimension-six-operator-count-tr-f-cubed-and-its-siblings.md | 10 | `\mathrm{GeV}`×9, `\mathrm{kg}`×1 | 20, 20, 33, 33, 78, 79, 183, 183, 184, 201 |
| 36 | the-direction-of-the-running-what-the-sign-of-b-zero-says-and-what-it-does-not.md | 2 | `\mathrm{GeV}`×2 | 70, 89 |
| 37 | the-direction-the-remainder-grows-alpha-over-pi-at-the-electron-mass-and-at-m-z.md | 4 | `\mathrm{GeV}`×2, `\mathrm{MeV}`×2 | 213, 213, 224, 224 |
| 38 | the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md | 43 | `\mathrm{s}`×28, `\mathrm{GeV}`×7, `\mathrm{TeV}`×7, `\mathrm{MeV}`×1 | 14, 14, 15, 23, 61, 62, 74, 74, 74, 75, 75, 75, 76, 76, 76, 77, 77, 77, 78, 78, 78, 82, 82, 82, 82, 88, 103, 105, 106, 106, 107, 108, 125, 131, 143, 144, 144, 149, 155, 157, 159, 173, 173 |
| 39 | the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion.md | 1 | `\mathrm{GeV}`×1 | 89 |
| 40 | the-effective-optical-metric-of-the-local-complex-structure.md | 0 |  |  |
| 41 | the-effective-theory-of-qcd-chiral-perturbation-theory-the-derivative-cut-and-the-matching-at-the-qcd-scale.md | 4 | `\mathrm{MeV}`×3, `\mathrm{GeV}`×1 | 56, 262, 263, 263 |
| 42 | the-eight-weyl-fields-above-m-c.md | 1 | `\mathrm{kg}`×1 | 62 |
| 43 | the-electric-dipole-moment-and-the-biquaternion-anti-hermitian-structure.md | 25 | `\mathrm{C\,m}`×14, `\mathrm{TeV}`×6, `\mathrm{m}`×3, `\mathrm{eV\,m}`×1, `\mathrm{kg}`×1 | 57, 85, 307, 316, 329, 330, 331, 332, 342, 342, 345, 345, 348, 348, 351, 354, 356, 356, 371, 495, 495, 495, 520, 521, 522 |
| 44 | the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.md | 3 | `\mathrm{MeV}`×2, `\mathrm{T}`×1 | 27, 110, 111 |
| | **TOTAL** | **263** | | |

The 44 paths, in the order above, are the contents of the slice (all under `articles_physics/`):

```
articles_physics/relativistic-mechanics-from-the-dirac-wave.md
articles_physics/relativistic-non-quantum-approximation-as-a-particular-case-of-the-smeft-lagrangian-the-loop-cut-alone-the-amplitude-that-varies-slowly-and-the-ledger-that-does-not-move.md
articles_physics/reserved-letters-conventions.md
articles_physics/six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.md
articles_physics/spin-fluid-physics-in-biquaternionic-form.md
articles_physics/squeezing-beyond-the-biquaternion-algebra.md
articles_physics/static-chromo-coulomb-exact-at-zeroth-order-and-wrong-at-first.md
articles_physics/su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form.md
articles_physics/subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md
articles_physics/superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md
articles_physics/the-aharonov-casher-effect-in-biquaternionic-form.md
articles_physics/the-applications-of-qcd-the-parton-model-jets-and-hadron-structure.md
articles_physics/the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form.md
articles_physics/the-baryon-as-n-quarks-why-only-one-mass-grows.md
articles_physics/the-bound-that-becomes-zero.md
articles_physics/the-broken-vacuum-the-matrix-direction-id-the-negative-minimum-and-the-classical-source.md
articles_physics/the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md
articles_physics/the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.md
articles_physics/the-charge-theorem-the-sextet-cannot-be-recomposed-into-the-weak-pair.md
articles_physics/the-chiral-condensate-an-order-parameter-the-corner-produces-and-cannot-compute.md
articles_physics/the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.md
articles_physics/the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant.md
articles_physics/the-classical-electron-radius-and-the-compton-wavelength-two-lengths-the-corner-cannot-reconcile.md
articles_physics/the-closed-time-path-action-one-action-on-two-branches.md
articles_physics/the-coefficient-at-work-the-strong-running-the-landau-pole-and-the-content-meter.md
articles_physics/the-conformal-group-in-biquaternionic-form.md
articles_physics/the-corner-that-was-made-of-the-coupling.md
articles_physics/the-corner-the-parameters-cannot-price-z-alpha-squared-is-hydrogen-s.md
articles_physics/the-corner-whose-expansion-parameter-is-another-corner-s-v-against-alpha-s.md
articles_physics/the-corner-with-no-theory-side-number-v-squared-over-four-and-nothing-else.md
articles_physics/the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.md
articles_physics/the-cutoff-at-m-e-the-positron-threshold-as-the-corners-own-error-bar.md
articles_physics/the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.md
articles_physics/the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory.md
articles_physics/the-dimension-six-operator-count-tr-f-cubed-and-its-siblings.md
articles_physics/the-direction-of-the-running-what-the-sign-of-b-zero-says-and-what-it-does-not.md
articles_physics/the-direction-the-remainder-grows-alpha-over-pi-at-the-electron-mass-and-at-m-z.md
articles_physics/the-duration-of-the-primordial-phase-a-clock-the-action-does-not-supply-thirty-one-e-folds-and-why-the-duration-is-not-the-description.md
articles_physics/the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion.md
articles_physics/the-effective-optical-metric-of-the-local-complex-structure.md
articles_physics/the-effective-theory-of-qcd-chiral-perturbation-theory-the-derivative-cut-and-the-matching-at-the-qcd-scale.md
articles_physics/the-eight-weyl-fields-above-m-c.md
articles_physics/the-electric-dipole-moment-and-the-biquaternion-anti-hermitian-structure.md
articles_physics/the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.md
```

## 4. The two numbers

- **Files carrying at least one real unit: 37** (of 44).
- **Total real units: 263.**

The seven files with none:

- `reserved-letters-conventions.md`
- `squeezing-beyond-the-biquaternion-algebra.md`
- `superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md`
- `the-case-with-no-force-thermodynamics-two-decoupled-baths-and-a-trace-the-coupling-never-entered.md`
- `the-closed-time-path-action-one-action-on-two-branches.md`
- `the-conformal-group-in-biquaternionic-form.md`
- `the-effective-optical-metric-of-the-local-complex-structure.md`

## 5. Commands run

All from the repository root. `/tmp/extract2.py` is a brace-matching extractor (a plain `grep` truncates `\mathrm{GeV^{-2}}` at the inner brace); `/tmp/compute.py` applies the rule below. Re-running them on the present files reproduces 1,964 / 263 / 37 exactly (checked after the audit directory was rewritten).

```bash
# 0. the slice
cat articles_internal/audits/_sweep-list-2.txt          # 44 paths (file since removed; list is in §3)

# 1. prescribed first pass, per file
for f in $(cat articles_internal/audits/_sweep-list-2.txt); do
  echo "=== $f"; grep -nE '\\mathrm\{[^}]*\}' "$f"; done > /tmp/mathrm_grep.txt

# 2. brace-matched extraction -> /tmp/mathrm2.json  (1964 occurrences)
#    (grep truncates \mathrm{GeV^{-2}} at the inner brace, so the braces are matched)
python3 - <<'PYX'
import json,re
files=[l.strip() for l in open('articles_internal/audits/_sweep-list-2.txt') if l.strip()]
out=[]
for f in files:
    t=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\\mathrm\{', t):
        i=m.end(); depth=1; j=i
        while j<len(t) and depth:
            if t[j]=='{': depth+=1
            elif t[j]=='}': depth-=1
            j+=1
        if depth==0:
            out.append([f, t.count('\n',0,m.start())+1, m.start(), j, t[m.start():j]])
json.dump(out, open('/tmp/mathrm2.json','w'))
print(len(out))            # 1964
PYX

# 3. classification + totals
#    (applies the rule printed below; prints 'FILES WITH >=1 37' and 'TOTAL UNITS 263')

# 4. collision contexts (printed each hit with its line)
python3 - <<'PY'
import json;d=json.load(open('/tmp/mathrm2.json'))
for f,i,a,b,t in d: print(f,i,t,open(f).read().split(chr(10))[i-1][max(0,a-70):a+60])
PY

# 5. headings, table headers and captions naming units
#    (headings: '^#{1,6} ' | grep -iE '\b(kg|GeV|...|second|...)\b'
#     headers : '|' row followed by a |---| separator row, cell containing a unit word)
#    shapes B/C/D/E of §6:
python3 /tmp/shapes.py          # hybrid, prose, planck-symbol scans
```

Classification rule (`/tmp/compute.py`), which is what makes 263 exact rather than 280:

```python
UNIT_MULTI = {'GeV','MeV','TeV','eV','keV','MHz','kg','kg^2','fm','nm','m^{2}','m^{-1}',
  'm^{-3}','s^{-1}','mm\\,s^{-1}','C\\,m','C\\,m^{-3}','A\\,m^{-2}','V/m','C/m','eV/T',
  'eV\\,m','TeV\\,m','MeV\\,fm','GeV^{4}','GeV^{-2}','MeV^{2}','MeV^{3}','nb','Wb','T'}

c  = token[8:-1]                 # contents of \mathrm{...}
pre = line[:offset]              # text before the token on that line
prev, prev2 = last non-space char, and the char before it
if c == 'm': unit iff prev == '\\' or (prev == ',' and prev2 == '\\,')
if c == 's': unit iff prev == '\\' or prev == '}' or (prev == ',' and prev2 == '\\,')
else:        unit iff c in UNIT_MULTI
```

So `$3.86\times10^{-13}\,\mathrm{m}$` counts and `$q_{\mathrm{m}}$` does not; `$1.67\times10^{-24}\,\mathrm{s}$` counts and `$c_{\mathrm{s}}$` does not. The rule is positional on purpose: in this slice every `\mathrm{m}` and `\mathrm{s}` in unit position is preceded by `\,`, `\ ` or a closing brace, and every subscript one by `_` or `,` without a preceding `\,`.

## 6. The five shapes the `\mathrm` scan misses, in this slice

The brief lists five further shapes that carry a unit without a `\mathrm` token. Counted here separately, by the same rule, so the migrating agent has the whole of the slice and not just the 263:

| shape | occurrences | files |
|---|---:|---:|
| A. bare unit symbol immediately after math (`$250$ TeV`) | 248 | 20 |
| B. hybrid: unit word outside math, exponent inside (`s$^{-1}$`) | 3 | 2 |
| C. unit word in prose (`in MeV`, `in kilograms`, `the number of metres`) | 17 | 8 |
| D. unit named in a heading, table header or table cell | 6 | 5 |
| E. Planck-unit symbol multiplying an operator (`l_P^{2}\Box`) | 0 | 0 |

None of these is a `\mathrm` token, so none is in the 263; all of them are units under the target state.

### 6-A. Bare unit after math — 248 occurrences, 20 files

Rule: a `$` that closes a math span ending in a digit or a `}`, followed by a single/multi-letter unit symbol (`GeV MeV TeV keV eV kg fm nm cm mm km Hz MHz Pa Wb nb rad` or `m s K J C T N W g`), not followed by a letter. Line numbers are listed in full so each can be checked.

| file | n | tokens | lines |
|---|---:|---|---|
| the-classical-electron-radius-and-the-compton-wavelength-two-lengths-the-corner-cannot-reconcile.md | 33 | mx28,MeVx2,eVx2,nmx1 | 13,14,31,35,37,38,57,58,62,89,108,120,161,164,180,203,209,210,211,213,219,222,227,228,233,234,235,236,246,247,248,249,252 |
| six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.md | 29 | TeVx26,kgx2,GeVx1 | 60,114,116,138,138,138,148,148,148,148,152,153,154,158,158,158,158,158,158,188,208,208,221,224,248,248,248,250,250 |
| the-corner-the-parameters-cannot-price-z-alpha-squared-is-hydrogen-s.md | 26 | eVx17,MeVx7,fmx2 | 13,13,14,36,36,37,54,59,59,69,71,72,73,74,75,100,100,142,160,160,160,167,168,178,221,222 |
| the-baryon-as-n-quarks-why-only-one-mass-grows.md | 24 | GeVx20,fmx4 | 14,15,29,29,57,57,59,61,71,71,78,81,102,109,114,114,126,127,128,136,137,150,151,152 |
| the-dimension-six-operator-count-tr-f-cubed-and-its-siblings.md | 22 | GeVx14,MeVx7,kgx1 | 20,24,25,39,39,78,79,81,81,82,82,83,116,136,172,185,185,186,186,201,201,213 |
| the-chiral-condensate-an-order-parameter-the-corner-produces-and-cannot-compute.md | 20 | MeVx20 | 14,18,18,29,29,57,59,68,68,77,77,100,100,100,101,131,138,152,153,154 |
| the-cutoff-at-m-e-the-positron-threshold-as-the-corners-own-error-bar.md | 15 | MeVx8,mx5,keVx2 | 13,37,37,38,40,188,190,204,205,206,209,222,228,229,245 |
| the-chiral-theory-and-the-lagrangian-the-pion-and-the-decay-constant.md | 13 | kgx13 | 220,232,232,232,232,232,232,411,411,411,411,411,434 |
| the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory.md | 10 | mx4,MeVx3,sx2,Jx1 | 98,99,100,101,208,209,210,212,213,237 |
| the-corner-whose-expansion-parameter-is-another-corner-s-v-against-alpha-s.md | 8 | GeVx8 | 71,112,117,132,150,170,186,189 |
| the-charge-theorem-the-sextet-cannot-be-recomposed-into-the-weak-pair.md | 7 | GeVx4,TeVx2,kgx1 | 193,194,196,224,249,249,263 |
| the-corner-with-no-theory-side-number-v-squared-over-four-and-nothing-else.md | 7 | eVx3,mx2,GeVx1,MeVx1 | 33,100,100,103,182,183,208 |
| static-chromo-coulomb-exact-at-zeroth-order-and-wrong-at-first.md | 6 | GeVx3,fmx3 | 63,77,77,85,96,162 |
| the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form.md | 6 | kgx6 | 149,149,163,241,241,265 |
| the-direction-the-remainder-grows-alpha-over-pi-at-the-electron-mass-and-at-m-z.md | 6 | GeVx3,MeVx3 | 43,43,206,207,268,269 |
| the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.md | 6 | Tx5,MeVx1 | 110,181,185,188,240,254 |
| the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.md | 5 | kgx5 | 339,349,349,503,503 |
| the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.md | 2 | GeVx1,nbx1 | 244,244 |
| the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.md | 2 | mx1,sx1 | 273,273 |
| the-bound-that-becomes-zero.md | 1 | GeVx1 | 280 |
| **TOTAL** | **248** | GeV:56,MeV:52,m:40,TeV:28,kg:28,eV:22,fm:9,T:5,s:3,keV:2,J:1,nb:1,nm:1 | |

By token: GeV:56,MeV:52,m:40,TeV:28,kg:28,eV:22,fm:9,T:5,s:3,keV:2,J:1,nb:1,nm:1.

The worst file, `six-leptoquarks-...md`, writes `TeV` outside math 26 times; it is also the file with the largest `\mathrm{TeV}` count, so its whole scale statement is in units.

### 6-B. Hybrid: unit outside math, exponent inside — 3 occurrences, 2 files

| file:line | written |
|---|---|
| `the-current-algebra-of-electrodynamics-...-polar-chart.md:273` | `$0.5\dots\approx2.47\times10^{20}$ s$^{-1}$` |
| `the-density-that-does-not-know-h-...md:101` | table cell `$7.764\times10^{20}$ s$^{-1}$` |
| `the-density-that-does-not-know-h-...md:213` | `$7.76\times10^{20}$ s$^{-1}$` |

### 6-C. Unit words in prose — 17 occurrences, 8 files

| file:line | phrase | note |
|---|---|---|
| `reserved-letters-conventions.md:54` | "the time in seconds" | convention language |
| `reserved-letters-conventions.md:56` | "a time in seconds is written" | convention language |
| `six-leptoquarks-...md:114` | table cell "in TeV" | also §6-D |
| `six-leptoquarks-...md:258` | table cell "in TeV" | also §6-D |
| `the-chiral-condensate-an-order-parameter-...md:101` | "in MeV" | value |
| `the-density-that-does-not-know-h-...md:152` | "every mass in kilograms" | value |
| `the-density-that-does-not-know-h-...md:152` | "every length in metres" | value |
| `the-density-that-does-not-know-h-...md:211` | "$m_ec^{2}$ in joules" | value |
| `the-duration-of-the-primordial-phase-...md:84` | heading "Short in Seconds" | also §6-D |
| `the-duration-of-the-primordial-phase-...md:101` | "The comparisons in seconds" | value |
| `the-effective-optical-metric-...md:12` | "in seconds the same form is" | convention language |
| `the-effective-optical-metric-...md:18` | "Read in seconds" | convention language |
| `the-effective-optical-metric-...md:60` | "read in seconds" | convention language |
| `the-effective-optical-metric-...md:64` | "Read in seconds" | convention language |
| `the-effective-optical-metric-...md:86` | "read in seconds" | convention language |
| `the-electric-dipole-moment-...md:348` | "the number of metres that the bound quotes" | value |
| `the-electrodynamic-effective-theory-euler-heisenberg-...md:110` | "In MeV units, $m_e=0.511$ MeV" | value |

Two further regex hits were rejected as ordinals, not units: "of second order" (`static-chromo-coulomb-...md:94`, `the-effective-theory-of-qcd-chiral-...md:123`). The nine "read in seconds" hits are the units article's own phrasing for the temporal slot, so a migrating agent should treat them as the convention's wording rather than as stray SI values.

### 6-D. Units named in headings, table headers and cells — 6 occurrences, 5 files

The six locations, all listed in §2b: one section heading ("Short in Seconds"), one table header naming **kg** (`$m_{\mathrm{exp}}$ (kg)`), one table header naming **eV** ("relative to $13.6$ eV"), two table cells naming **TeV** ("in TeV", `six-leptoquarks-...md:114` and `:258`, both also in 6-C), and one table header whose only unit is a `\mathrm{s}` token already counted in §1 (so that one overlaps the 263 and is not a new unit).

Correction to a first pass: the earlier heading scan missed the heading at `the-duration-...md:84` because "Seconds" is capitalised and `\bsecond\b` does not match it. The heading is real and is the only heading in the slice that names a unit.

### 6-E. Planck-unit symbols on operators — 0 occurrences

No `l_P`, `m_P`, `t_P`, `E_P`, `T_P` or `q_P` appears anywhere in the 44 files. Nothing in this slice is written as a Planck unit times an operator, so shape E has no work here.

## 7. Reconciliation with the authority documents

### 7.1 Conversion entries — the units article is right, the instruction table is one digit low in three rows

Recomputed from the article's own constants ($c$, $h$, $G$, $k_B$, $\epsilon_0$ unrationalised), 30 significant digits:

| entry | instruction table | units-article text | recomputed | verdict |
|---|---|---|---|---|
| $1/l_P$ | $2.468{,}312\times10^{34}$ | $2.468\,313\times10^{34}$ | $2.46831270\times10^{34}$ | **article right** |
| $1/t_P$ | $7.399{,}816\times10^{42}$ | $7.399\,815\times10^{42}$ | $7.39981532\times10^{42}$ | **article right** |
| $1\ \mathrm{GeV}$ | $3.267{,}634\times10^{-20}$ | $3.267\,635\times10^{-20}$ | $3.26763458\times10^{-20}$ | **article right** |

The instruction rows for MeV, keV, eV and TeV inherit the GeV digit, so they are one digit low as well (e.g. $1\ \mathrm{MeV}=3.267{,}634\times10^{-23}$ should read $3.267\,635\times10^{-23}$). The rows that agree: $\ell_P$, $t_P$, $m_P$, $1/m_P$, $T_P$, $1/T_P$, $E_P$ in joules, $q_P$, $1/q_P$. Per the brief, the units article wins; the instruction table needs the three digits corrected before any agent quotes them.

### 7.2 Corpus totals — two documents state different numbers

| source | articles with a unit | token occurrences |
|---|---:|---:|
| *Migration Shards* census, 2026-12-05 | 200 | 1779 |
| migration brief, present session | 331 files | 2071 |

The gap is 292 tokens and 131 files, with no merges recorded in between (the shard table still shows every shard "running"). This slice cannot adjudicate it: it is 44 files and 263 units, consistent with either. Report only.

### 7.3 The census's per-unit table counts `C`, `J`, `K` as coulomb, joule and kelvin

The census lists `C` 50, `J` 54, `K` 62 — 166 of the 1779. In this slice those three letters occur 44 + 11 + 6 = 61 times and **not one** is a unit: `\mathrm{C}` is $\mathbb{C}$ in $\mathrm{C}^*$-algebra or a conformal chart label, `\mathrm{J}` is an involution / orbit map / Gordon-metric label, `\mathrm{K}` is the Keldysh kernel. If the corpus ratio resembles this one, roughly a tenth of the census total (166 of 1779) and many of its 200 "unit-carrying" articles are not units at all. This does not contradict the units article — the article never calls these units — but "zero is the target and the count is the measure" cannot be reached by a measure that counts them, and an agent told to remove `\mathrm{C}` from a $\mathrm{C}^*$-algebra would break the mathematics.

### 7.4 Convention breaches noticed while classifying (not units; reported, not fixed)

- `the-closed-time-path-action-...md:87,90,96,102,102,164` — $K_{\mathrm{K}}$ for the Keldysh kernel. *Common Elements Conventions* says the bare letter $K$ names none of the three and that the Keldysh component is $G_{\mathrm{Kel}}$; the rename was applied to the letter but the subscript was left as the single letter.
- `squeezing-beyond-the-biquaternion-algebra.md:215,215,255,305` — $\mathrm{C}^*$ for $\mathbb{C}^*$. The complex numbers are $\mathbb{C}$; `\mathrm` is for upright labels and the conventions reserve `\mathbb` for number sets.
- `reserved-letters-conventions.md:26,126` — $\mathrm{H}_{\mathrm{hvs}}$: the word is set in roman inside roman.
- `relativistic-mechanics-from-the-dirac-wave.md:135` — $\mathrm{F}(\tilde V_\Phi)$ for the four-force. The conventions name it $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$; `\mathrm{F}` reads as a farad in any unit scan, which is why it lands in the collision table.
- `the-closed-time-path-action-...md:122` — a table header reads "what the second copy means"; harmless, but it is the only reason a "second" regex fires on a header row.

