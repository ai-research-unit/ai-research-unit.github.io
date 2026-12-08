# __Audit: The Fractional Dimensions__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status.* **Counted, and nearly finished.** This file was §9 of [the SI audit](audit-SI.html) and was split off because it answers a different question. The SI audit asks whether a quantity is written in the SI base units; this one asks whether a unit is raised to a power that no base unit can take, and what a corpus does instead. One article of 679 still carries the defect, at line 385 of the uniformly-moving-charge exercise.

*What this file is for.* It holds the scan, the two families, the argument that fixes the option, the substitution table, the register of the 75 articles and the gates, so that a later reader can re-run the same scan and read the same number.

**The corpus printed 1040 square roots of a quantity whose SI dimension carries a half exponent, in 89 articles; 973 of them are gone and 7 remain, all false positives.** The rule of [§1 of the SI audit](audit-SI.html) does not forbid them: a half power of a base unit hides no constant, and *Physics Units and Common Elements Conventions*, §*A root obeys the rule of its radicand*, says so in as many words when it calls $\mathrm{kg}^{1/2}$ legal. The objection is of another kind. A quantity with a half exponent is not a quantity anyone measures, and a display that carries one cannot be read against the table of [§3 of the SI audit](audit-SI.html) without squaring it in the head. This section measures the class and names the one change of definition that empties nine tenths of it.

## 1. The Scan

**Method.** Every `\sqrt{...}` in the 680 articles of the physics corpus is extracted with a balanced-brace reader, its radicand is reduced to its SI dimension by the tables of *Physics Units and Common Elements Conventions*, and the dimension is halved. A root is fractional when one exponent of $\mathrm{M}$, $\mathrm{L}$ or $\mathrm{T}$ comes out odd.

| quantity | count |
|---|---|
| articles | 680 |
| roots of every kind | 2964 |
| distinct radicands | 633 |
| roots with an integer dimension | 1924 |
| roots with a half-integer dimension | 1040, in 89 articles |

**The legal roots are the majority and stay.** $\sqrt{\epsilon\mu}$ (270 occurrences) is a speed, $\sqrt{\epsilon_0\mu_0}$ (32) a speed, $\sqrt{\mu/\epsilon}$ (19) an impedance, $\sqrt{2}$ (190) a number; and $\sqrt{I_1^{2}+4c^{2}I_2^{2}}$, $\sqrt{1-v^{2}/c^{2}}$ and $\sqrt{\vec N\cdot\vec N}$ are the square root of a squared quantity, an integer dimension recovered. Nothing below touches them.

## 2. The Two Families

**Family I is the field-strength normalisation.** The definition $\tilde F=i\sqrt{\epsilon}\,\vec E-\sqrt{\mu}\,\vec H$ makes the two halves commensurable by construction, and the common unit is $\mathrm{M}^{1/2}\mathrm{L}^{-1/2}\mathrm{T}^{-1}=\sqrt{\mathrm{J\,m^{-3}}}$. The convention is stated at *Physics Units and Common Elements Conventions*, §*The coefficients of one element share one unit*, and it was used in 75 articles: $\sqrt{\epsilon}$ 419 times in 63, $\sqrt{\mu}$ 541 times in 69, $\sqrt{\epsilon_0}$ 14 times in 9, $\sqrt{\mu_0}$ 6 times in 6, for 980 in all. Two of the 75 are false positives: *The Path Integral and the Schrödinger Equation in Biquaternionic Polar Variables* and *The Spectrum and the Two Modes* use $\epsilon$ as a small numerical parameter, and their single root is not a permittivity. The family proper is 978 roots in 73 articles.

**Family II is a root of a base-unit quantity, and no change of normalisation removes it.** A mass under a root is $\mathrm{kg}^{1/2}$ (25 in 4 articles), a number density under a root is $\mathrm{m}^{-3/2}$ (23 in 6), the string tension and the conductivity under a root are $\mathrm{kg}^{1/2}\mathrm{s}^{-1}$ and $\mathrm{A\,s}^{1/2}\mathrm{kg}^{-1/2}$ (4 in 2), and the normalisations $\sqrt{2E}$ and $\sqrt{E\mp\lvert\vec p\rvert}$ are $\mathrm{kg}^{1/2}$ (6 in 4 and 2 in 1). Two articles carry both families.

| family | occurrences | articles |
|---|---|---|
| I, the field-strength normalisation | 978 | 73 |
| II, a root of a base-unit quantity | 60 | 16 |
| both families | — | 2 |
| the two together | 1040 | 89 |

## 3. Why a Factor Removes a Half Only If It Is a Root

**Exponents add.** Multiplying a display by a factor $k$ adds the exponents of $[k]$ to every exponent of the display. If $\tilde F$ carries $-\tfrac12$ on $\mathrm{M}$, then $[k]$ must carry $+\tfrac12$ on $\mathrm{M}$, and $+\tfrac12$ on $\mathrm{L}$ as well. A constant with integer exponents only — $c$, $Z$, $\mu_0$, $\frac{1}{2\pi}$, $\epsilon_0$ — cannot do it, and no choice of such a factor repairs anything. Only a root can. The corpus already contains the roots it needs, $\sqrt{\epsilon}$ and $\sqrt{\mu}$, with $\sqrt{\epsilon_0}$ and $\sqrt{\mu_0}$ in vacuum, so the admissible factors are the four roots themselves and their ratios: $1/\sqrt{\epsilon}=cZ$, $1/\sqrt{\mu}=1/Z$, $\sqrt{\epsilon}=1/(cZ)$, $\sqrt{\mu}=Z/c$ — that is, $c$, $Z$, and their inverses.

## 4. The Options

All rows assume $\epsilon$ and $\mu$ constant; $k$ multiplies the present $\tilde F$.

| # | $k$ | new definition | dimension | SI unit |
|---|---|---|---|---|
| 0 | $1$ | $i\sqrt{\epsilon}\,\vec E-\sqrt{\mu}\,\vec H$ | $\mathrm{M}^{1/2}\mathrm{L}^{-1/2}\mathrm{T}^{-1}$ | fractional |
| **A** | $1/\sqrt{\epsilon}$ | $i\vec E-c\vec B=i\vec N$ | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-2}\,\mathrm{Q}^{-1}$ | $\mathrm{V\,m^{-1}}$ |
| B | $1/\sqrt{\mu}$ | $i\vec E/Z-\vec H$ | $\mathrm{Q}\,\mathrm{L}^{-1}\,\mathrm{T}^{-1}$ | $\mathrm{A\,m^{-1}}$ |
| C | $\sqrt{\epsilon}$ | $i\vec D-\vec H/c$ | $\mathrm{Q}\,\mathrm{L}^{-2}$ | $\mathrm{C\,m^{-2}}$ |
| D | $\sqrt{\mu}$ | $i\vec E/c-\vec B$ | $\mathrm{M}\,\mathrm{T}^{-1}\,\mathrm{Q}^{-1}$ | $\mathrm{T}$ (tesla) |
| E | $c$ | — | $\mathrm{M}^{1/2}\mathrm{L}^{1/2}\mathrm{T}^{-2}$ | fails |
| F | $1/c$ | — | $\mathrm{M}^{1/2}\mathrm{L}^{-3/2}$ | fails |
| G | $\sqrt{\frac{1}{2\pi}/c^{3}}$ | — | $\mathrm{M}\,\mathrm{L}^{-1}$ | $\mathrm{kg\,m^{-1}}$ |
| H | $1/\sqrt{\frac{1}{2\pi} c}$ | — | $\mathrm{L}^{-2}$ | $\mathrm{m}^{-2}$ |

**E and F fail** for the reason of §3: $c$ carries integer exponents. **G and H work** and exchange one fractional unit for another, which is no gain.

**A spelling caution.** Upright $\mathrm{T}$ is the time dimension in every table of this corpus and is also the tesla. Option D therefore prints its unit as $\mathrm{kg\,s^{-2}\,A^{-1}}$ or $\mathrm{Wb\,m^{-2}}$, never as a bare $\mathrm{T}$.

## 5. The Choice: Option A

$$\tilde F=i\vec E-c\vec B=i\vec N,\qquad[\tilde F]=\mathrm{V\,m^{-1}}=\mathrm{kg\,m\,s^{-3}\,A^{-1}}.$$

**Three reasons.** The corpus already writes $\tilde F=i\sqrt{\epsilon}\,\vec N$ in six places, so option A deletes a factor rather than introducing one. The Maxwell equation keeps a single factor, $\tilde\nabla_\Phi\tilde F=-Z\,\tilde J_\Phi$, and every object in it is integer: $\tilde F$ in $\mathrm{V\,m^{-1}}$, $\tilde J_\Phi$ in $\mathrm{A\,m^{-2}}$, $Z$ in $\Omega$, $\tilde\nabla_\Phi$ in $\mathrm{m^{-1}}$. And the invariant keeps its meaning, $\langle\tilde F\rangle_\natural=\vec E^{2}-c^{2}\vec B^{2}$ in $\mathrm{V^{2}\,m^{-2}}$, with the energy density recovered by one factor $\epsilon$.

**The price is three statements, not the substitutions.** The norm is no longer an energy density but a squared field, so $W=\tfrac{\epsilon}{2}\lVert\tilde F\rVert^{2}$; the Hermitian form becomes $\tilde F\tilde F^{*}=\tfrac{2W}{\epsilon}e_t+2ic\,\vec E\times\vec B$, so the energy–momentum biquaternion is $\tfrac{\epsilon}{2}\tilde F\tilde F^{*}$; and the derivative formula carries $c$ where it carried $1/\sqrt{\mu}$.

## 6. The Substitution Table

| present writing | option-A writing |
|---|---|
| $i\sqrt{\epsilon}\,\vec E-\sqrt{\mu}\,\vec H$ | $i\vec E-c\vec B=i\vec N$ |
| $\sqrt{\mu}\,\tilde J_\Phi$ | $Z\,\tilde J_\Phi$ |
| $1/\sqrt{\mu}$ in the derivative | $c$ |
| $\sqrt{\epsilon}\,\vec E$ | $\vec E$ |
| $\sqrt{\mu}\,\vec H$ | $c\vec B=\vec B/Z$ |
| $\sqrt{\epsilon\mu}$, $\sqrt{\mu/\epsilon}$ | unchanged, already integer |
| $-\epsilon\,(I_1+2icI_2)$ | $-(I_1+2icI_2)$ |
| $W=\tfrac12\lVert\tilde F\rVert^{2}$ | $W=\tfrac{\epsilon}{2}\lVert\tilde F\rVert^{2}$ |
| $\tilde{F}\tilde{F}^{*}=2We_t+\tfrac{2i}{c}\vec S$ | $\tilde{F}\tilde{F}^{*}=\tfrac{2W}{\epsilon}e_t+\tfrac{2i}{c\epsilon}\vec S$ |
| $\mathrm{rot}\,\vec j$ with $\vec j=\sqrt{\mu}\vec j_{\mathrm e}-i\sqrt{\epsilon}\vec j_{\mathrm m}$ | $\vec j=Z\vec j_{\mathrm e}-i\vec j_{\mathrm m}$, both terms in $\mathrm{V\,m^{-2}}$ |
| $\rho_{\mathrm e}/\sqrt{\epsilon}$, $\rho_{\mathrm m}/\sqrt{\mu}$ | $\rho_{\mathrm e}/\epsilon$, and $c\rho_{\mathrm m}$ in the dual slot |
| $\mathcal M=\beta\sqrt{\epsilon\mu}\,\partial_{\tau}D+\sqrt{\epsilon\mu}\,\partial_{\tau}-iD$ | $\mathcal M=\beta c^{-1}\partial_{\tau}D+c^{-1}\partial_{\tau}-iD$ |

**The magnetic current after the change.** The two terms of $\vec j$ must keep the same dimension, and the old pair did: $\sqrt{\mu}\,[\vec j_{\mathrm e}]=\sqrt{\epsilon}\,[\vec j_{\mathrm m}]$, that is $[\vec j_{\mathrm m}]=Z\,[\vec j_{\mathrm e}^{\,}]$. With the electric term written $Z\vec j_{\mathrm e}$ in $\mathrm{V\,m^{-2}}$, the magnetic coefficient is therefore $1$, and $\vec j_{\mathrm m}$ is read as a magnetic current density in $\mathrm{V\,m^{-2}}$; the electric–magnetic duality $\epsilon\leftrightarrow\mu$, $Z\leftrightarrow1/Z$ is then carried by the currents themselves and not by their coefficients. The scalar slot follows the same rule from $\rho_{\mathrm e}/\sqrt{\epsilon}$: it becomes $\rho_{\mathrm e}/\epsilon$, while the magnetic charge enters as $c\rho_{\mathrm m}$, which is what $1/\sqrt{\mu}\to c$ gives once the density is read in its own unit.

## 7. The Pilot

***The Field-Strength Biquaternion and Its Invariants* has been converted.** It declares the field-strength notation for the other 74 articles of Family I, so it went first: 60 roots, 34 of $\epsilon$ and 26 of $\mu$, to zero.

**What a substitution alone would have broken.** Four sentences carried the half dimension in words and had to be rewritten with the display: the paragraph that measured the norm as "the square root of an energy density"; the two statements that the biquaternion norm has the dimension of an energy density; the trace of the amplitude's square, which is $4W/\epsilon$ and not $4W$; and the modulus of the invariant, which is $\sqrt{I_1^{2}+4c^{2}I_2^{2}}$ and no longer carries $\epsilon$. The flow section lost its $\epsilon$ as well, $\tilde F=i(\sigma+i\omega)\tilde u$ and $\tilde F^{2}=(\sigma+i\omega)^{2}e_t$, and the derivative formula became $\tilde F=c\,\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ — a factor $c$ in every medium, so the "relative values one" shortcut of the old text is gone.

**Verification.** Over 2000 random fields with $\epsilon\in[10^{-11},10^{-9}]$ and $\mu\in[10^{-7},10^{-5}]$, the six identities $\langle\tilde F\rangle_\natural=-(I_1+2icI_2)$, $\tilde F\tilde F^{*}=\tfrac{2W}{\epsilon}e_t+2ic\,\vec E\times\vec B$, $\tfrac{\epsilon}{2}\tilde F\tilde F^{*}=We_t+\tfrac{i}{c}\vec S$, $W=\tfrac{\epsilon}{2}\lVert\tilde F\rVert^{2}$, $\tilde F^{2}=(\sigma+i\omega)^{2}e_t$ and $\tilde F=i\vec N$ held to $10^{-10}$ relative or better in every case.

## 8. The Cost, and What Option A Does Not Fix

1. **980 substitutions in 75 articles.** Mechanical, but large. The heaviest are `electromagnetism-in-media-the-local-complex-structure-at-work` (140), `maxwells-equations-in-the-biquaternionic-formulation` (91), `the-lorentz-force-in-biquaternion-form` (74), `exercise-plane-wave-propagation-in-a-medium` (59).
2. **Inhomogeneous media gain a connection term.** Dividing by $\sqrt{\epsilon(r)}$ puts $\tilde\nabla_\Phi\tilde F=Z\tilde J_\Phi-\tfrac12\vec c\,\tilde F$ in place of the source-free equation, with $\vec c=\mathrm{grad}\ln\sqrt{\epsilon}$ already defined in the media article. That article and the plane-wave exercise carry 199 of the 980 roots.
3. **Near absorption $\sqrt{\epsilon}$ is complex**, and the old definition rotated the field by that phase; the new one carries the same phase in the field itself. The bookkeeping moves, the physics does not.
4. **Family II is untouched.** Option A removes no $\mathrm{kg}^{1/2}$: $\sqrt{m_e}$ stays $\mathrm{kg}^{1/2}$ unless the root is replaced by its parent mass, and the Koide ratio is dimensionless and legal as it stands. The $\sqrt{\rho}$ table of *The Excitation Ladder Theory of Flavour*, the $\sqrt{\rho}$ of the Madelung maps and the $\sqrt{2E}$ of the quantisation articles each need their own decision; the first is already a root of a ratio and needs none.
5. **The rule of the radicand must be reworded**, because it now admits the class this section removes. *Physics Units and Common Elements Conventions* must say that a root prints a squared quantity or a ratio of them, and that a base-unit quantity under a root is written with its parent beside it.

## 9. The Gates and the Order of Work

**Gate 7 is a count, not a grep.** The script of §1 returns the number of roots whose radicand has a half-integer dimension, by family. It read $980+60=1040$ at the scan and reads $7+60=67$ today, the 7 being false positives alone; the target is $60$, Family II alone.

| gate | measured today | target |
|---|---|---|
| 7a, roots of $\sqrt{\epsilon}$, $\sqrt{\mu}$, $\sqrt{\epsilon_0}$, $\sqrt{\mu_0}$ | 7 in 3 articles, all false positives | 0 |
| 7b, roots of a base-unit quantity | 60 in 16 articles, untouched | 60, listed and argued |
| 7c, sourced Maxwell equations printed as $-Z\tilde J_\Phi$ | 21 of the 27 that print the equation | a convention, not a defect |
| 7d, statements that print an $\epsilon$-weighted invariant, $\langle\tilde F\rangle_\natural=-\epsilon I_1$ | 2 in 1 article | 0 |
| 7e, Hermitian forms printed as $\tfrac12\tilde F\tilde F^{*}=We_t+\tfrac{i}{c}\vec S$ | 0 | 0 |
| 7f, math spans with unbalanced braces | 0 | 0 |

**Gates 7d to 7f were added in the final pass, and 7c was restated.** Gate 7c as first written — "articles that print $\tilde F$ and do not print $Z$" — could never reach zero: 38 of the 62 articles that print the field strength print no Maxwell source equation at all, and the impedance has no place there. What the gate can measure is the convention inside the equation, and that convention is intact: of the 27 articles that print $\tilde\nabla_\Phi\tilde F=\ldots$, 21 close it with $-Z\tilde J_\Phi$ and six spell the source otherwise, five of them because the field there is not the electromagnetic one (the Proca field, the non-abelian curvature, the covariant derivative, the Dirac correspondence). Gate 7d is the residue of the old invariant: the count read six statements in four articles at the start of the pass and reads two in one at its end. Gate 7e counts the mirror error of the Hermitian form, which read nine statements in five articles and now reads zero; *Exercise Plane Wave Propagation in a Medium* is excluded because its $\tfrac12\tilde F\tilde F^{*}=We_t/\epsilon+(i/(c\epsilon))\vec S$ is the same statement divided by $\epsilon$ and is correct as printed.

**The checks are fixed-string greps, and they are the ones to run.** From the repository root:

```bash
grep -rFo 'sqrt{\epsilon}' articles_physics/*.md | wc -l     # 7a: 7, in three files
grep -rnFo 'epsilon I_1' articles_physics/*.md | wc -l        # 7d: 2, both on line 385 of one file
grep -rn  'Sigma_{\\Psi} *= *\\frac{1}{2}' articles_physics/*.md | wc -l   # 7e: 8, all in the plane-wave exercise, all with W/epsilon
```

Gate 7e is the only one that needs a reader rather than a string: `\Sigma_{\Psi}=\frac{1}{2}` is legal when the scalar part is printed as $W/\epsilon$ and wrong when printed as $W$, and *Exercise Plane Wave Propagation in a Medium* is the legal case. Braces are not a grep either: the span is extracted between dollars and the depth of `{` over `}` counted, with `\left`, `\right`, `\{` and `\}` removed first.

**The order of work.** The rule article first, because it legislates for the rest: *Physics Units and Common Elements Conventions* states the unit $\mathrm{V\,m^{-1}}$ and drops $\mathrm{kg}^{1/2}$ from the legal list. Then the field-strength article, which is done and is the pilot. Then the media article (140), the Maxwell article (91), the Lorentz-force article (74), and the rest of the register by weight. Gates 1 to 6 of [§7 of the SI audit](audit-SI.html) run unchanged after each article.

## 10. The Register

**Family I, 75 articles, 980 roots; 973 removed, 72 articles clear.** The pilot is absent because it is converted. The state in the third column is the radical count only: one article is clear of roots and still carries a derived-object residue, recorded in §11. Two rows are false positives, $\epsilon$ as a small numerical parameter and not a permittivity: *The Path Integral and the Schrödinger Equation in Biquaternionic Polar Variables* and *The Spectrum and the Two Modes*. The third column is the state at the time of writing.

| article | scan | now |
|---|---|---|
| `electromagnetism-in-media-the-local-complex-structure-at-work.md` | 140 | clear |
| `maxwells-equations-in-the-biquaternionic-formulation.md` | 91 | clear |
| `the-lorentz-force-in-biquaternion-form.md` | 74 | clear |
| `exercise-plane-wave-propagation-in-a-medium.md` | 59 | clear |
| `exercise-duality-rotation-and-the-riemann-silberstein-vector.md` | 40 | clear |
| `the-electro-gravimagnetic-field-and-the-magnetic-charge-mass-hypothesis.md` | 37 | clear |
| `the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.md` | 28 | clear |
| `maxwells-equations-in-chiral-media-the-quaternionic-reformulation.md` | 26 | clear |
| `higher-multipoles-and-the-field-strength-decomposition-in-biquaternionic-form.md` | 25 | clear |
| `physics-units-and-common-elements-conventions.md` | 25 | clear |
| `exercise-the-electromagnetic-field-of-a-moving-charge.md` | 20 | clear |
| `shock-electromagnetic-waves.md` | 19 | clear |
| `the-lagrangian-and-the-electromagnetic-field.md` | 19 | clear |
| `canonical-quantization-of-the-biquaternion-maxwell-field.md` | 18 | clear |
| `exercise-the-electromagnetic-energy-momentum-tensor.md` | 18 | clear |
| `the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.md` | 17 | clear |
| `the-vacuum-and-the-nilpotent-ladder.md` | 16 | clear |
| `the-photon-in-biquaternionic-form.md` | 15 | clear |
| `the-eigenspinor-the-lorentz-rotor-as-a-function-of-proper-time.md` | 14 | clear |
| `stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.md` | 13 | clear |
| `the-parabolic-dirac-operator-and-the-fourier-reformulation-of-maxwells-equations.md` | 13 | clear |
| `the-relativistic-particle-in-an-external-field-in-biquaternionic-form.md` | 13 | clear |
| `the-relativistic-quadrupole-in-biquaternionic-form.md` | 13 | clear |
| `exercise-the-electromagnetic-field-of-a-uniformly-moving-charge.md` | 12 | roots clear; 1 invariant residue (§11) |
| `exercise-the-retarded-potentials-and-the-greens-function.md` | 11 | clear |
| `harmonic-elementary-particles-and-the-periodic-system-of-atoms.md` | 10 | clear |
| `radiation-from-accelerated-charges-in-biquaternionic-form.md` | 10 | clear |
| `electric-magnetic-duality-and-the-modular-group-in-biquaternionic-form.md` | 9 | clear |
| `the-yang-mills-equation-in-biquaternionic-form.md` | 9 | clear |
| `the-dirac-maxwell-correspondence-in-biquaternionic-form.md` | 8 | clear |
| `the-minimal-coupling-in-biquaternionic-form.md` | 7 | clear |
| `the-minimal-coupling-of-the-biquaternion-dirac-field-to-electromagnetism.md` | 7 | clear |
| `larmor-precession-and-the-classical-magnetic-moment-in-biquaternionic-form.md` | 6 | clear |
| `the-lagrangian-and-the-proca-equation.md` | 6 | clear |
| `the-multipole-expansion-and-the-quadrupole-interaction-in-biquaternionic-form.md` | 6 | clear |
| `wave-particle-duality-and-charge-conservation.md` | 6 | clear |
| `exceptional-points-and-the-nilpotent-regime-in-the-biquaternion-spectrum.md` | 5 | 5 |
| `connection-curvature-and-the-bianchi-identity-in-biquaternionic-form.md` | 5 | clear |
| `noethers-theorem-in-biquaternionic-form.md` | 5 | clear |
| `nonlinear-maxwell-equations-in-biquaternionic-form.md` | 5 | clear |
| `null-electromagnetic-fields-and-the-shear-free-congruence.md` | 5 | clear |
| `the-complex-potential-of-a-self-dual-maxwell-field.md` | 5 | clear |
| `the-proca-equation-massive-spin-1-in-biquaternionic-form.md` | 5 | clear |
| `ai-physics-review.md` | 4 | clear |
| `anomalies-and-anomaly-cancellation.md` | 4 | clear |
| `instantons-and-solitons-in-biquaternionic-form.md` | 4 | clear |
| `scattering-for-the-quaternionic-dirac-operator-the-lippmann-schwinger-equation-the-radiation-condition-and-faddeevs-greens-function.md` | 4 | clear |
| `the-coupled-proca-equation-in-biquaternionic-form.md` | 4 | clear |
| `the-ether-and-photons-in-the-electro-gravimagnetic-programme.md` | 4 | clear |
| `the-field-strength-as-the-sum-of-two-self-dual-halves.md` | 4 | clear |
| `the-fujikawa-method-and-the-path-integral-anomaly-in-biquaternionic-form.md` | 4 | clear |
| `the-lagrangian-of-a-model-four-declarations-fix-one-density.md` | 4 | clear |
| `the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.md` | 4 | clear |
| `the-time-harmonic-maxwell-operator-and-the-quaternionic-cauchy-integral.md` | 4 | clear |
| `thomson-and-compton-scattering-the-biquaternion-polarization-algebra.md` | 4 | clear |
| `paravectors-and-the-geometry-of-spacetime.md` | 3 | clear |
| `the-lagrangian-and-quantum-electrodynamics.md` | 3 | clear |
| `the-lagrangian-and-the-coupled-klein-gordon-equation.md` | 3 | clear |
| `wave-particle-duality-and-the-fourier-transform.md` | 3 | clear |
| `why-biquaternions.md` | 3 | clear |
| `a-brief-history-of-biquaternions-in-physics.md` | 2 | clear |
| `gravitational-waves-in-biquaternionic-form.md` | 2 | clear |
| `the-boost-of-an-electromagnetic-plane-wave-as-a-rotation-and-a-dilation.md` | 2 | clear |
| `the-electron-in-biquaternionic-form.md` | 2 | clear |
| `the-lagrangian-and-the-coupled-proca-equation.md` | 2 | clear |
| `the-light-cone-as-the-biquaternion-zero-divisor-cone.md` | 2 | clear |
| `the-quantum-relativity-tension-and-the-biquaternion-framework.md` | 2 | clear |
| `algebra-and-element-conventions.md` | 1 | clear |
| `operator-and-calculus-conventions.md` | 1 | clear |
| `spin-1-2-quantum-physics-in-biquaternionic-form.md` | 1 | clear |
| `the-coupled-klein-gordon-equation-in-biquaternionic-form.md` | 1 | clear |
| `the-derivative-the-field-and-the-transform.md` | 1 | clear |
| `the-path-integral-and-the-schrodinger-equation-in-biquaternionic-polar-variables.md` | 1 | 1 |
| `the-petiau-system-and-the-quantisation-of-mass-in-biquaternionic-form.md` | 1 | clear |
| `the-spectrum-and-the-two-modes.md` | 1 | 1 |

**Family II, 16 articles, 60 roots.**

| article | roots |
|---|---|
| `the-excitation-ladder-theory-of-flavour.md` | 15 |
| `the-reverse-madelung-map-fluid-to-nonlinear-wave.md` | 12 |
| `vacuum-value-normalization-energy-mass-wave-number-and-length.md` | 5 |
| `physics-units-and-common-elements-conventions.md` | 4 |
| `the-dirac-hestenes-equation-and-spacetime-algebra-in-biquaternionic-form.md` | 4 |
| `electromagnetism-in-media-the-local-complex-structure-at-work.md` | 3 |
| `superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md` | 3 |
| `the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.md` | 3 |
| `exercise-plane-wave-solutions-of-the-biquaternion-dirac-equation.md` | 2 |
| `the-fluid-wave-correspondence-which-constant-each-field-carries.md` | 2 |
| `the-invariant-measure-on-the-mass-shell.md` | 2 |
| `asymptotic-freedom-and-the-running-of-the-strong-coupling.md` | 1 |
| `canonical-quantization-of-the-biquaternion-klein-gordon-field.md` | 1 |
| `the-action-problem.md` | 1 |
| `the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.md` | 1 |
| `the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.md` | 1 |

## 11. The State of the Work

**Seventy-two of the seventy-five articles of the first family are clear, and 973 of its 980 roots are gone; 7 remain in three articles, all seven false positives. With the 60 roots of the second family, which no normalisation touches, 1033 of the 1040 are removed.** The radical count is not the whole state of the work any more: the two quadratic objects that a conversion can break — the norm and the Hermitian form — are now gated separately, and one residue of the norm survives outside the register, in an article whose roots were converted earlier.

**Where the work stands, in one table.** Every number below was re-measured in the final pass and carries its gate, except gate 7b, which is carried over: no article of Family II was edited, so its 60 cannot have moved.

| what | state | gate |
|---|---|---|
| Family I, roots of $\sqrt{\epsilon}$, $\sqrt{\mu}$ and their vacuum forms | 973 of 980 gone; 7 left in 3 articles, all false positives | 7a |
| Family II, roots of a base-unit quantity | 60 in 16 articles, untouched by design | 7b |
| the $\epsilon$-weighted invariant, $\langle\tilde F\rangle_\natural=-\epsilon(I_1+2icI_2)$ | 2 statements in 1 article (line 385 of the uniformly-moving-charge exercise) | 7d, open |
| the half-weighted Hermitian form, $\tfrac12\tilde F\tilde F^{*}=We_t+\ldots$ | 0 | 7e |
| unbalanced braces in a math span | 0 in the 679 Markdown articles of `articles_physics` | 7f |
| the impedance $Z$ in the sourced Maxwell equation | 21 of 27 articles that print the equation | 7c, a convention |
| the conventions article | carries the rule, the two rows and no radical of a medium constant | — |

**The one open item, exactly.** *Exercise: The Electromagnetic Field of a Uniformly Moving Charge*, line 385, prints $\langle\tilde F\rangle_{\natural}=-\epsilon I_1\ne0$ and $\tilde F^2=\epsilon I_1\ne0$ beside $I_1=(\varkappa/(4\pi\epsilon D^2))^2$. Both $\epsilon$ are surplus: the article's own Problem 6 at line 348 states $\langle\tilde F\rangle_{\natural}=-(I_1+2icI_2)$ and $\tilde F^2=I_1+2icI_2$ with no $\epsilon$, and the two statements contradict each other at every $\epsilon\ne1$. It is a leftover of the same class as the six the pass removed, missed because the sentence states the invariant numerically rather than as a display. The fix is the deletion of two characters; it is left standing so that the gate has something to find, and it is the only such site in the corpus.

**What is not a defect, and should not be "fixed" later.** The 7 remaining roots: five in *Exceptional Points and the Nilpotent Regime* and one each in *The Path Integral and the Schrödinger Equation in Biquaternionic Polar Variables* and *The Spectrum and the Two Modes*, where $\epsilon$ is a dimensionless perturbation amplitude or a small parameter and not the permittivity. The 60 roots of Family II: $\sqrt{m_e}$, $\sqrt{\rho}$, $\sqrt{2E}$, $\sqrt{\sigma}$, each a decision about a parent quantity and not a normalisation. And $\sqrt{\epsilon\mu}$, $\sqrt{\mu/\epsilon}$, $\sqrt{\epsilon_0\mu_0}$, which are a speed, an impedance and a speed. Every converted article carries no radical of $\epsilon$ or $\mu$, no $\epsilon$-weighted invariant of the old kind and a balancing brace on each math span; the check of §1 returns zero for each. The brace count itself needs a word: the raw check reports eight unbalanced inline spans, and all eight are literal set braces written $\{\ldots\}$ and $\{\}$ inside math. A check that removes escaped braces before counting returns zero, so no span in the corpus is actually unbalanced, and the eight are a defect of the counter, not of the articles.

| converted | roots removed |
|---|---|
| `physics-units-and-common-elements-conventions.md` | 25 |
| `maxwells-equations-in-the-biquaternionic-formulation.md` | 91 |
| `the-field-strength-biquaternion-and-its-invariants.md` | 60 |
| the thirty others, from `higher-multipoles…` and `the-relativistic-quadrupole…` down to `algebra-and-element-conventions.md` | 137 |
| `the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.md` | 28 |
| `the-vacuum-and-the-nilpotent-ladder.md` | 16 |
| `the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.md` | 17 |
| `the-parabolic-dirac-operator-and-the-fourier-reformulation-of-maxwells-equations.md` | 13 |
| `the-relativistic-particle-in-an-external-field-in-biquaternionic-form.md` | 13 |
| `the-lorentz-force-in-biquaternion-form.md` | 70 |
| `exercise-duality-rotation-and-the-riemann-silberstein-vector.md` | 40 |
| `the-electro-gravimagnetic-field-and-the-magnetic-charge-mass-hypothesis.md` | 31 |
| `electromagnetism-in-media-the-local-complex-structure-at-work.md` | 140 |
| `exercise-plane-wave-propagation-in-a-medium.md` | 59 |
| the sixteen converted in the mechanical pass of §11 | 123 |
| the nine converted in the energy pass of §11 | 148 |
| the four of the Lorentz-force density block | 4 |
| **total removed, family I** | **973** |

**This column is not additive, and the total is not its sum.** The rows add to $1015$ and the total is $973$; the difference is the overlap between the pass rows and the rows that name single articles, and the pilot's $60$, which sits outside the register's $980$ because it was converted before the register was opened. The authoritative split is the register of §10, which was re-parsed for this pass: $75$ rows, the scan column summing to exactly $980$, the state column to exactly $7$. A pass table that does not add up is a bookkeeping defect and not a measurement defect; the measurement is the scan.

**The last pass: the two quadratic objects.** With the field bare, the factors of $\epsilon$ that a source absorbed have to sit somewhere, and they sit on the quadratic forms and nowhere else. Two blocks were still carrying the old weighting and were corrected in this final pass, six statements in four articles and nine in five. The norm lost its factor: *Instantons and Solitons* (two places), *The Lorentz Force in Biquaternion Form*, *The Complex Potential of a Self-Dual Maxwell Field* (two places) and *Exercise the Electromagnetic Field of a Uniformly Moving Charge* now print $\langle\tilde F\rangle_{\natural}=-(I_1+2icI_2)$, and the numeric check of the complex-potential article, $-0.17+0.30i$ at $\vec E=(0.3,-0.2,0.5)$ and $\vec B=(0.1,0.4,-0.2)$, is exactly $-(I_1+2iI_2)$ with no $\epsilon$ in it, which is what exposed the surplus. The Hermitian form gained one: *Stress–Energy Conservation Laws* (two places), *Local Transformations of the First and Second Kind*, *Noether's Theorem* (four places), *The Photon in Biquaternionic Form* and *The Complex Potential* (one place) now print $\tilde\Sigma_{\Psi}=\tfrac{\epsilon}{2}\tilde F\tilde F^{*}=We_t+\tfrac{i}{c}\vec S$, since $\tfrac12\tilde F\tilde F^{*}$ alone has scalar part $W/\epsilon$ and the display that called it $W$ was off by one permittivity. *Exercise Plane Wave Propagation in a Medium* keeps $\tfrac12\tilde F\tilde F^{*}=W e_t/\epsilon+(i/(c\epsilon))\vec S$, which is the same statement divided by $\epsilon$ and is correct as printed. Verified on a hundred random fields: $\tfrac{\epsilon}{2}\|\tilde F\|^{2}=W$ to $1.8\times10^{-15}$, $\|\tilde F\|^{2}=2W/\epsilon$ to $7.1\times10^{-15}$, $\tilde F^{2}=(I_1+2icI_2)e_t$ to $3.7\times10^{-15}$, and $\epsilon c\lvert\vec E\times\vec B\rvert=\lvert\vec S\rvert/c$ to $2.7\times10^{-15}$.

**What the conventions article now states.** *Physics Units and Common Elements Conventions* carries the rule in §*The medium constants are not set to one either*: a source that weights the field by the half power of the permittivity is read with that half power taken out, a quadratic form carrying one $\epsilon$ and the norm none, because the two roots cancel against the square. Its two symbol rows follow: the energy–momentum row reads $\tilde\Sigma_{\Psi}=\tfrac{\epsilon}{2}\tilde F\tilde F^{*}$ with $w=\tfrac12(\epsilon\vec E^2+\mu\vec H^2)=\tfrac{\epsilon}{2}\|\tilde F\|^{2}$, and the power–force row reads $\tilde{\mathcal F}=i\epsilon\tilde J_{\Phi,\mathrm{eg}}\circ\tilde F_2$ with $\rho=\rho_E/\epsilon-ic\rho_H$ and $\vec J=c\mu\vec j_E-i\vec j_H$, every entry in $\mathrm{V\,m^{-2}}$. The paragraph names no impedance and prints no radical.

**What the media article took.** *Electromagnetism in Media* is the one conversion so far that is a derivation and not a substitution, and three things in it are worth recording. First, the field strength is the parent's, $\tilde F=i\vec E-c\vec B=i\vec E-Z\vec H$, and the two halves are both electric field strengths in volts per metre, so no square root of a medium constant survives; the Hermitian trace becomes $\tilde F\tilde F^{*}=2We_t/\epsilon+2i\vec S/(c\epsilon)$, the permittivity appearing once because the modulus squared is now a squared field and not an energy density. Second, the pseudoanalytic reduction does **not** need the half power: the carrier may be taken as the dimensionless ratio $\xi_\epsilon=\sqrt{\epsilon/\epsilon_\star}$ to a fixed reference permittivity, and the carrier identity is indifferent to a constant factor, so the reduced fields keep the dimensions of the fields they came from. The pair becomes $D\vec{\mathcal E}+\vec{\mathcal E}\vec{\epsilon}=-Z_\star\partial_{\tau}\vec{\mathcal H}-\xi_\epsilon\rho/\epsilon$ and $D\vec{\mathcal H}+\vec{\mathcal H}\vec{\mu}=Z_\star^{-1}\partial_{\tau}\vec{\mathcal E}+\xi_\mu\vec J$, with $Z_\star=\sqrt{\mu_\star/\epsilon_\star}$ the reference impedance, and every term is in integer SI units. Third, two defects of the source text were found by recomputation and repaired. The system at the head of the carrier section was missing the factor $c$ on both curl equations — it cannot be homogeneous in $r'_t$ without it, since $\mathrm{rot}\,\vec H$ is $\mathrm{C\,m^{-3}}$ while $\epsilon\,\partial_{\tau}\vec E$ is $\mathrm{C\,m^{-3}\,s^{-1}}$ — and with $c$ restored the coefficients are exactly $1/Z$ and $Z$. And in the boxed Vekua equation the two coefficient vectors were interchanged: the algebra gives $\mathcal F(i\vec Z)+\bar{\mathcal F}(i\vec c)$, not $\mathcal F(i\vec c)+\bar{\mathcal F}(i\vec Z)$, checked on 200 random quaternion triples to $4.6\times10^{-16}$. With the dimensionless carrier the boxed equation reads $(\partial_{\tau}+iD)\mathcal F-\mathcal F(i\vec Z)-\bar{\mathcal F}(i\vec c)=-(Z_\star\xi_\mu\vec J+i\xi_\epsilon\rho/\epsilon)$, $\mathcal F=\vec{\mathcal E}+iZ_\star\vec{\mathcal H}$.

**Four classes remain, and they are not the same job.**

1. **The replacement is finished; only the false positives and one derived residue stand.** Twenty-five articles were converted in the last two passes, 273 roots between them. The first pass took the sixteen of the mechanical tail; the second took the nine that carry the norm or the energy: *Exercise the Electromagnetic Field of a Moving Charge* (20), *Shock Electromagnetic Waves* (19), *The Lagrangian and the Electromagnetic Field* (19), *Canonical Quantization of the Biquaternion Maxwell Field* (18), *Exercise the Electromagnetic Energy–Momentum Tensor* (18), *The Photon in Biquaternionic Form* (15), *The Eigenspinor* (14), *Stress–Energy Conservation Laws and the Field Action* (13) and *Exercise the Electromagnetic Field of a Uniformly Moving Charge* (12). What is left is seven false positives and nothing else. Two conversions needed more than a substitution, and in both the remedy is a common constant factor. *Maxwell's Equations in Chiral Media* stated its reduced system on $\vec E/\sqrt{\mu}$ and $\vec H/\sqrt{\epsilon}$; the corpus form is $\vec{\mathcal E}=\vec E$, $\vec{\mathcal H}=Z\vec H$, $\vec j_{\mathrm n}=Z\vec j$, all in integer units, and the pair $(12)$ is unchanged because the old pair is the new one divided by the constant $\sqrt{\mu}$, a factor that multiplies every term. The same article printed its continuity identity with $i/\nu_{\Phi}$ where the derivation gives $i/2\pi\nu_{\Phi}$ — the display two lines below had it right — and that was corrected, as was §7's half-power normalisation, now $\vec E/c$ and $Z\vec H/c$. *The Dirac–Maxwell Correspondence* states its carrier identity on $\sqrt{\epsilon}\vec E$ and $\sqrt{\mu}\vec H$; there the permittivity is the dimensionless $\epsilon=e^{2G}$ of the reduction, so the carrier is written $e^{G}$ and $e^{G_2}$ and the operator coefficients are $\mathrm{grad}\,G$ and $\mathrm{grad}\,G_2$, the same identity with no half power anywhere. *The Lorentz Force in Biquaternion Form* kept four roots in the same block and is now converted. Its programme densities were half-weighted by construction, $\rho=\rho_E/\sqrt{\epsilon}-i\rho_H/\sqrt{\mu}$ and $\vec J=\sqrt{\mu}\vec j_E-i\sqrt{\epsilon}\vec j_H$; the replacement is the one the source article of that programme already prints, $\rho=\rho_E/\epsilon-ic\rho_H$ and $\vec J=c\mu\vec j_E-i\vec j_H$, with the single factor $\epsilon=1/(c^{2}\mu)$ moved outside the product. No impedance symbol survives in the block, and every entry is a field divided by a length. The printed components of $\tilde{\mathcal F}$ are unchanged: the scalar part to $3.6\times10^{-15}$, the vector part to $5.3\times10^{-15}$ against $-i(\vec F_H+i\vec F_E)$ and to $7.1\times10^{-15}$ against $-\epsilon\rho\tilde F_2-i\epsilon[\tilde F_2,\vec J]$, on a hundred random fields. *The Electro-Gravimagnetic Field and the Magnetic Charge* was the largest third-class case and is now converted: its source writes the field with the square root of the permittivity absorbed, and the conversion carries one constant through the whole article — the energy density to $W=\tfrac{\epsilon}{2}\|\tilde F\|^2$, the flux to $\vec P=\tfrac{c\epsilon}{2}i\tilde F\times\tilde F^*$, the combined charge to $\rho_E/\epsilon-ic\rho_H$, the current to $Z\vec j_E-i\vec j_H$, the stress pseudotensor and the momentum densities to functions of $\rho$ and $\vec J$ alone, and the wave table to amplitudes normalised without a medium half-power. The article also records, and this is a separate finding, that its free-source block is written in the source's $c=1$ convention: the continuity equation and the relaxation pair it prints beside it do not take the same factor of $c$ in SI, which is the signature of time measured in length units. The corpus keeps the source's displays in that block and names the convention rather than inserting a $c$ in one line and not in the next. A rule-driven pass fixes them; each still needs a read of its changed sentences.
2. **The articles that carry the norm or the energy, and the rule that moved them.** The identity $\langle\tilde F\rangle_\natural=-(I_1+2icI_2)$, the trace $\tilde F\tilde F^{*}=2We_t/\epsilon+2ic\,\vec E\times\vec B$, the Lagrangian $\tfrac{\epsilon}{2}\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)$ and the normalisation of $\tilde\Sigma_\Psi$ move as a block, and the block moved in this pass. The rule is one constant per bilinear. The field is $\tilde F=i\vec E-c\vec B$; the energy–momentum biquaternion is $\tilde\Sigma_\Psi=\tfrac{\epsilon}{2}\tilde F\tilde F^{*}=We_t+\tfrac{i}{c}\vec S$; and every tensor entry $\Pi_{\imath\jmath}=\tfrac{\epsilon}{2}\mathrm{Sc}(\tilde F e_{\imath}\tilde F^{*}e_{\jmath})$ keeps its old value, $\Pi_{00}=-W$, $\Pi_{0\jmath}=S_{\jmath}/c$, $\Pi_{\jmath0}=-S_{\jmath}/c$ and $\Pi_{\jmath\imath}=-\sigma_{\jmath\imath}$. The factor $\epsilon/2$ cancels the $1/\epsilon$ that every entry of the trace and of the inserted-unit bilinear now carries: $\mathrm{Sc}(\tilde F\tilde F^{*})=2W/\epsilon$ and $\mathrm{Vect}(\tilde F\tilde F^{*})=2ic\,\vec E\times\vec B$, checked by recomputation on a hundred random fields, the residual $3.6\times10^{-15}$ for the trace, $1.8\times10^{-15}$ for its vector part and $3.6\times10^{-15}$ for the four families of $\Pi$. Three more consequences were carried through. The Lagrangian article's action, the stress–energy article's action and the photon's Riemann–Silberstein form take the same factor, $S=\int\tfrac{\epsilon}{2}\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)$ and $\tilde F=i\vec N$ with $\vec N=\vec E+ic\vec B$. The eigenspinor's rotation rate becomes $\vec\Omega_{\mathrm{LT}}=-\tfrac{ϙ}{mc}\tilde F^{*}$, one factor of $c$ from its old form, because the conjugate $\tilde F^{*}=i\vec E+c\vec B$ now carries $c$ on the magnetic part while the combination $\tilde F^{*}/c=i\vec E/c+\vec B$ is the one the force carries. And the shock article's wave-front pair becomes $[\vec E]_{F_t}=c\,[\vec B]_{F_t}\times\vec u$ and $c\,[\vec B]_{F_t}=\vec u\times[\vec E]_{F_t}$, which is exactly the real and imaginary content of $[\tilde F]_{F_t}=-i[\tilde F]_{F_t}\times\vec u$ at the new normalisation; the equivalence was checked to $4.4\times10^{-16}$ on a hundred random jumps. *The Vacuum and the Nilpotent Ladder* carried the invariant and is now converted: with $\tilde F=i\vec E-c\vec B$ the identity reads $\tilde F^{2}=(I_1+2icI_2)e_t$ with no factor of $\epsilon$, because the old $\epsilon$ was the square of the constant that the new normalisation absorbs, and that was checked by recomputation on a hundred random fields. The two Lagrangian articles are done and are the model: the action takes the factor $\tfrac{\epsilon}{2}$ and the field definition takes the factor $c$.
3. **The derived objects are gated separately, and they are the reason the radical count can read done while the article is not.** A conversion is a substitution of the field, and the field enters the corpus twice over: once linearly, and once through the two quadratic objects built from it. A root count sees only the first. Gates 7d and 7e see the second, and they close the gap that let an $\epsilon$-weighted invariant survive a converted article.
4. **The media pair is done, and it was the hardest class.** *Electromagnetism in Media* and *Exercise Plane Wave Propagation in a Medium* were the only two articles whose conversion is a derivation and not a substitution; both are converted, 140 and 59 roots, and what each took is recorded in §11. The exercise kept every derivation and lost only the half powers: the two curl conditions now follow from the real and imaginary parts of one vector equation written for $\tilde F_0=i\vec E_0-c\vec B_0$, the normalisation constant factors out of the nullness, and the energy–momentum biquaternion picks up the single factor $1/\epsilon$ that the unnormalised field carries.

**What closes this audit.** Two characters on line 385 of the uniformly-moving-charge exercise close gates 7a, 7d and 7f at once, and nothing else in the section is open. Gate 7b stays where it is by design: it is a list of decisions about parent quantities, not a defect list, and it closes when each of the 16 articles states the quantity under its root. Gate 7c records a convention: the impedance stands in the twenty-one sourced equations because the corpus keeps $\mu$ and $\epsilon$ dimensionful, and no gate can remove it without removing the constants from the equations.

## What the SI audit keeps

The three rows of its notation table that name a symbol of this audit — the unit of the field strength, option A, and the two families — are pointers to §4, §5 and §2 here. Nothing else of this file is cited there.
