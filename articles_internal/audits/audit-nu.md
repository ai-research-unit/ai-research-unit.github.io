# __Migration Nu: The Wavenumber $\nu$ and the Element $\tilde\Upsilon$__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **Decided and measured, not yet executed.** The decision is fixed and the census is taken; the order of operations of §10 has not been run. Counts are as of the day of measurement, on `articles_physics` with 678 articles.

*What the file is for.* It is the whole bookkeeping of one substitution, $k=2\pi\nu$. The substitution is one line; everything else here exists because the naive version of it, a search-and-replace that leaves the $2\pi$ alone, produces a corpus wrong by $2\pi$ in every exponent and by $4\pi^{2}$ in every d'Alembertian, and renders perfectly while doing so.

*The reader's contract, in five lines.*

1. **This is a change of unit, not a rename.** Every $k$ becomes $2\pi\nu$, and the $2\pi$ moves from one side of the equation to the other. It is never deleted.
2. **After the migration, a $2\pi$ next to a $\nu$ marks an angle, a derivative or an angular frequency, and nothing else.** A $2\pi$ in a pure definition is a missed simplification; a missing $2\pi$ in a phase is a factor error.
3. **A wave number is never bare.** Every $\nu$ carries a subscript, and a roman subscript means the neutrino.
4. **The keep-list of §5 is read before the first edit.** $k_B$, the integer $k$, $\kappa$ outside the Cauchy shift, and the kaons do not migrate.
5. **Numbers are recomputed, not re-lettered.** The numeric test of §11, to $10^{-12}$ relative, is the only one that catches a missing $2\pi$.

## 1. The Decision

The letter $k$ loses the role of wave number everywhere in the corpus. The wave number becomes $\nu=k/2\pi=1/\lambda$, the number of wavelengths per unit length, the *spectroscopic wave number* and the spatial frequency. The wave-number biquaternion $\tilde K_{\Phi}$ becomes $\tilde\Upsilon_{\Phi}$ and is defined by division by $h$ alone,

$$
\tilde\Upsilon_{\Phi}:=\frac{\tilde P_{\Phi}}{h},
$$

instead of $\tilde K_{\Phi}=\frac{2\pi\tilde P_{\Phi}}{h}$.

**This is a change of unit and not a rename.** Every $k$ in the corpus equals $2\pi\nu$, so every formula keeps its value only if the $2\pi$ is put back where it belongs. A search-and-replace that maps `k_m` to `\nu_m` and leaves the $2\pi$ alone produces a corpus wrong by $2\pi$ in the exponent and by $4\pi^{2}$ in the d'Alembertian, and it will render perfectly while doing so. The whole content of this file is the bookkeeping that prevents that.

**Why the change pays.** With $h$ in the corpus and not $\hbar$, the new definition is exact in one symbol: $\nu=p/h$ and $\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}/h$. The wavelength becomes a plain reciprocal, $\lambda=1/\nu$, the Compton wavelength becomes $1/\nu_m$ with no $2\pi$ in sight, and the corpus stops carrying two incompatible readings of $k$: an angle per unit length in one section and a count of waves per unit length in another. The $2\pi$ survives only where an angle, a derivative or an angular frequency is meant, which is exactly where the factor is physical.

The cost is explicit and is paid in one place: the *radian* reading. The corpus's own "distance per radian", $1/k_m=386.159\ \mathrm{fm}$ for the electron, becomes $1/(2\pi\nu_m)$, and the Zitterbewegung amplitude becomes $1/(4\pi\nu_m)$. Both are still $\mathsf{L}$, both are still correct, and both now show why the $2\pi$ sits there.

## 2. The Substitution Rule, in One Line

One line generates the entire map:

$$
k=2\pi\nu,\qquad \tilde K_{\Phi}=2\pi\tilde\Upsilon_{\Phi}.
$$

Substitute, then simplify. Because most definitions carry $2\pi$ in the numerator, the substitution cancels it there, and the $2\pi$ reappears on the other side of the equation. The rule for auditing the result is one sentence:

> **After the migration, every $2\pi$ next to a $\nu$ marks an angle, a derivative, or an angular frequency, and nothing else.**

A $2\pi$ beside a $\nu$ in a pure definition, $2\pi\nu_m=mc/h$, is a missed simplification. A missing $2\pi$ in $\tilde\nabla_\Phi\tilde\Xi=2\pi i\tilde\Upsilon_{\Phi}\tilde\Xi$ is a factor error by $2\pi$ in every phase of the series.

## 3. The Target Letters, and the Three Hazards

Both are free, measured on `articles_physics`, `articles_internal` and `articles_maths`.

| letter | now | verdict |
|---|---|---|
| `\Upsilon` | 0 occurrences in the three corpora | free |
| `\nu` | 208, every one $\nu_{\mathrm{neu}}$, the neutrino | free for the wave number, but never bare |
| `\upsilon` | 138, the Lanczos coordinates $\zeta,\eta,\upsilon$ | occupied, and a visual twin of $\nu$ |
| `\tilde K` | 1 329 | to be retired |
| `K_L`, `K_S`, `K_0` | 53 and 26, kaons and a kernel | stay |

**Why $\Upsilon$.** It is the only capital Greek letter the corpus has not spent, it joins the family that already carries elements, $\tilde\Xi$ for a field, $\Phi$ and $\Psi$ for the two sectors, and it frees $K$ for the three objects that share it today: the kaons $K_L$ and $K_S$, the free kernel $K_0$, and the Kähler structure in the mathematical articles.

**KaTeX.** Verified before writing this file: $\tilde\Upsilon_{\Phi}$, $\vec{\tilde\nu}_{\Phi}$, $\tilde\nu_t'$, $\nu_m=\frac{mc}{h}$, $-\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}=\nu_m^{2}$, $\Box_\Phi-4\pi^{2}\nu_m^{2}$, $\lambda_C=\frac{1}{\nu_m}$ and $\theta=2\pi(\vec{\tilde\nu}_{\Phi}\cdot\vec r_{\Phi}-\tilde\nu_t'r_t')$ all compile. `\Upsilon` is a plain token, so `\tilde\Upsilon_\Phi` works unbraced exactly as `\tilde K_\Phi` does; brace it anyway, for the same reason as the index pass.

**Three hazards, all typographic and all real.**

1. **$\nu$ and $\upsilon$ are near-twins** in a serif math font. The 138 Lanczos $\upsilon$ sites are one article; the wave number $\nu$ will be in 325. The guard is the subscript: a wave number is never bare.
2. **$\nu$ and $\nu_{\mathrm{neu}}$.** The neutrino keeps its $\mathrm{neu}$ label throughout. The rule: *a roman subscript means the neutrino, a plain or italic subscript means a wave number.* $\nu_m$ is a mass wave number; $\nu_{\mathrm{neu}}$ is a particle.
3. **$\Upsilon$ and $Y$, and the $\Upsilon$ meson.** The corpus mentions neither quarkonium nor the $\Upsilon$ resonance today. If it ever does, the element is distinguishable by the tilde and the sector subscript.

## 4. The Census

Measured on `articles_physics`, 678 articles.

| family | tokens | files | destination |
|---|---|---|---|
| $\tilde K$ (the element) | 1 329 | 84 | $\tilde\Upsilon$ |
| $k_m$, $k_{m_e}$, $k_{m_i}$ | 4 186 | 259 | $\nu_m$, $\nu_{m_e}$ |
| $k_{\Phi}$, $\lvert\vec k_{\Phi}\rvert$ | 2 725 | 172 | $\nu_{\Phi}$ |
| $\vec k$ | 1 561 | 150 | $\vec\nu$ |
| $k_t'$ | 906 | 76 | $\nu_t'$ |
| $k_{\imath}$, $k_{\jmath}$, $k_\eta$, $k_i$ | 178 | 36 | $\nu_{\imath}$, $\nu_{\jmath}$, $\nu_\eta$ |
| $k_{\mathrm{s}}$ (root of a quadratic), $k_{\mathrm{eu}}$, $k_{\mathrm{hel}}$ | 182 | 15 | $\nu$ with the same labels |
| bare $k$ in math | 231 + 1 686 | 257 | **case by case**, see below |
| $\kappa$ | 2 261 | 151 | only the Cauchy shift migrates |
| $k_v$ (electroweak scale as a wave number) | 20 | 1 | $\nu_v$, in `articles_internal` |
| $k_f$ (Koide's coefficient) | 6 | 1 | unchanged, dimensionless |

The wave number families in the first seven rows total **10 944 token occurrences in 332 files**. The vector $\vec k_{\Phi}$ and its modulus $k_{\Phi}$ are counted one each, so the number of distinct sites is smaller than the row sum; the file count is the number that matters, and 332 of the 678 articles carry a wave number.

## 5. What Must Not Migrate

| form | count | role |
|---|---|---|
| $k_B$, $k_BT$ | 361 | Boltzmann constant, $2\pi\rho c k_B$, $e^{-E/k_BT}$ |
| $k$ as an integer index | 9 named sites, many more in sums | Fourier mode, summation label, $\{i,j,k\}$ of the quaternion |
| $k$ inside $\mathfrak{k}$, $\mathfrak{su}(2)$ etc. | — | Lie algebra, a fraktur letter and not a Latin $k$ |
| $k$ as a dimensionless parameter, $k=\tfrac13$ | — | a fit coefficient, not a wave number |
| $k_f$ | 6 | Koide's shape coefficient, $\sqrt{3Q-1}$ |
| $k_B$, $k_0$ as kernel labels | 26 | $K_0$ the free kernel of a propagator |
| $K_L$, $K_S$, $K^{*}$ | 53 | kaons |
| $\kappa$ outside $\kappa=-ik_m$ | most of 2 261 | curvature, coupling, the Cauchy shift's neighbours |
| $\lambda$, $\omega$, $\Gamma$ | — | not wave numbers, and unchanged |

The bare $k$ is the only family that cannot be done by rule. Measured contexts: the quaternion units $i,j,k$, integer summation labels, the Lie algebra $\mathfrak{k}$, a dimensionless fit parameter, and one running scale in `the-renormalization-group-in-biquaternionic-form.md`. That last one is a momentum scale and stays a momentum.

## 6. The Pattern Map

Every row is a formula shape that occurs in `the-three-wavenumbers-of-a-particle.md` and is copied by the rest of the corpus.

| object | now | after |
|---|---|---|
| the element | $\tilde K_{\Phi}=\frac{2\pi\tilde P_{\Phi}}{h}$ | $\tilde\Upsilon_{\Phi}=\frac{\tilde P_{\Phi}}{h}$ |
| its coefficients | $\tilde K_{\Phi}=ik_t'e_t+\vec k_{\Phi}$ | $\tilde\Upsilon_{\Phi}=i\nu_t'e_t+\vec\nu_{\Phi}$ |
| the mass | $k_m=\frac{2\pi mc}{h}$ | $\nu_m=\frac{mc}{h}$ |
| the momentum | $\vec k_{\Phi}=\frac{2\pi\vec p_{\Phi}}{h}$, $k_{\Phi}=\lvert\vec k_{\Phi}\rvert$ | $\vec\nu_{\Phi}=\frac{\vec p_{\Phi}}{h}$, $\nu_{\Phi}=\lvert\vec\nu_{\Phi}\rvert$ |
| the energy | $k_t'=\frac{2\pi E}{hc}$ | $\nu_t'=\frac{E}{hc}$ |
| the norm | $-\langle\tilde K_{\Phi}\rangle_{\natural}=k_m^{2}$ | $-\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}=\nu_m^{2}$ |
| the shell | $k_t'{}^{2}=k_{\Phi}^{2}+k_m^{2}$ | $\nu_t'{}^{2}=\nu_{\Phi}^{2}+\nu_m^{2}$ |
| the ratios | $\frac{k_t'}{k_m}=\gamma$, $\frac{k_{\Phi}}{k_t'}=\beta$ | unchanged in form |
| the Compton wavelength | $\lambda_C=\frac{2\pi}{k_m}=2.426\ \mathrm{pm}$ | $\lambda_C=\frac{1}{\nu_m}=2.426\ \mathrm{pm}$ |
| the length per radian | $\frac{1}{k_m}=386.159\ \mathrm{fm}$ | $\frac{1}{2\pi\nu_m}=386.159\ \mathrm{fm}$ |
| the Zitterbewegung amplitude | $\frac{1}{2k_m}$ | $\frac{1}{4\pi\nu_m}$ |
| the rest frequency | $\omega_C=c\,k_m$ | $\omega_C=2\pi c\,\nu_m$, with $f=c\,\nu_m$ named for the first time |
| the derivative | $\tilde\nabla_\Phi\tilde\Xi=i\tilde K_{\Phi}\tilde\Xi$ | $\tilde\nabla_\Phi\tilde\Xi=2\pi i\tilde\Upsilon_{\Phi}\tilde\Xi$ |
| the d'Alembertian | $\Box_\Phi\tilde\Xi=k_m^{2}\tilde\Xi$ | $\Box_\Phi\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$ |
| the massive operator | $\Box_\Phi-k_m^{2}$ | $\Box_\Phi-4\pi^{2}\nu_m^{2}$ |
| the exponent | $\mathrm{Sc}(\tilde K_{\Phi}\tilde R_{\Phi}^{\natural})$ | $2\pi\,\mathrm{Sc}(\tilde\Upsilon_{\Phi}\tilde R_{\Phi}^{\natural})$ |
| the phase | $\theta=\frac{2\pi p\cdot x}{h}=\omega r_t'-\vec k_{\Phi}\cdot\vec r_{\Phi}$ | $\theta=2\pi\left(\vec\nu_{\Phi}\cdot\vec r_{\Phi}-\nu_t'r_t'\right)$ |
| the Cauchy shift | $\kappa=-ik_m$ | $\kappa=-2\pi i\nu_m$ |
| the massless case | $k_m=0$ | $\nu_m=0$ |
| the Yukawa range | $1/k_m$ | $\frac{1}{2\pi\nu_m}$ |
| the non-relativistic criterion | $k_{\Phi}\ll k_m$ | $\nu_{\Phi}\ll\nu_m$ |

Note the pattern: the five rows marked *unchanged* are homogeneous in $k$, so $\nu$ drops straight in. Every row that gains a factor gains it because an angle, a derivative or an angular frequency is present.

## 7. The Prose That Inverts

Three passages do not survive re-lettering. They currently state the opposite of the new convention and must be rewritten, not searched and replaced.

1. **§The dimensions.** "All three are inverse lengths" stays. But $\frac{h}{2\pi}$ is no longer one of the factors: it is $h$, and the dimension line becomes $\frac{\mathsf{M}\mathsf{L}\mathsf{T}^{-1}}{\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-1}}=\mathsf{L}^{-1}$ with $h$ in the denominator. The check is the same and the arithmetic changes.
2. **§Why $\frac{h}{2\pi}$ and not $h$.** The heading inverts. The series now uses $h$, the reduced wave number is $2\pi\nu$, and the sentence "the ordinary wave number is $k_{\Phi}/(2\pi)$" becomes "the angular wave number is $2\pi\nu_{\Phi}$". Every claim in the passage is true after the swap and false before it.
3. **§What a Wave Number Is.** "It counts radians per unit length" is no longer the reading of the symbol: the symbol now counts waves per unit length, and radians per unit length is $2\pi\nu$. The sentence "the ordinary wave number, the count of turns per metre, is $k_{\Phi}/(2\pi)$" becomes "the angular form, radians per metre, is $2\pi\nu_{\Phi}$". The four readings survive; their order swaps.

The article's title, *The Three Wavenumbers of a Particle*, stays correct and becomes more literal.

## 8. The Numeric Tables

Values change, so every table that quotes a $k$ is recomputed and not re-lettered. There are 78 sites in 7 files with $\mathrm{m^{-1}}$ and 5 with $\mathrm{m^{-2}}$.

| quantity | now | after |
|---|---|---|
| electron $k_m$ | $2.589605\times10^{12}\ \mathrm{m^{-1}}$ | $\nu_m=4.121484\times10^{11}\ \mathrm{m^{-1}}$ |
| electron $1/k_m$ | $386.159\ \mathrm{fm}$ | $\frac{1}{2\pi\nu_m}=386.159\ \mathrm{fm}$ |
| electron $\lambda_C$ | $2.426\ \mathrm{pm}$ | $\frac{1}{\nu_m}=2.426\ \mathrm{pm}$ |
| electron $\omega_C$ | $c\,k_m=7.7634\times10^{20}\ \mathrm{s^{-1}}$ | $2\pi c\,\nu_m=7.7634\times10^{20}\ \mathrm{s^{-1}}$, and $f=c\,\nu_m=1.2356\times10^{20}\ \mathrm{Hz}$ |
| at $1\ \mathrm{MeV}$ | $k_t'=5.0677\times10^{12}$, $k_{\Phi}=4.3561\times10^{12}\ \mathrm{m^{-1}}$ | $\nu_t'=8.0655\times10^{11}$, $\nu_{\Phi}=6.9330\times10^{11}\ \mathrm{m^{-1}}$ |
| the shell, in $\mathrm{m^{-2}}$ | $-2.568\times10^{25}+1.898\times10^{25}=-6.70\times10^{24}$ | $-6.505\times10^{23}+4.806\times10^{23}=-1.699\times10^{23}$ |

The last row is the check that the whole migration is arithmetically consistent: $k^{2}$ becomes $4\pi^{2}\nu^{2}$, a factor $39.478$, and $6.70\times10^{24}/39.478=1.697\times10^{23}$.

## 9. The Declaration Lines

The definition lives in one article and is quoted everywhere else. It must migrate first.

- `the-three-wavenumbers-of-a-particle.md` — the definition, the dimension line, the four readings, the notation table. Every other article copies a shape from here.
- `operator-and-calculus-conventions.md` — the line "with $k_m=\frac{2\pi mc}{h}$ the mass wave number, the inverse of the mass length", which becomes "with $\nu_m=\frac{mc}{h}$ the mass wave number, the number of waves per unit length".
- `physics-units-and-common-elements-conventions.md` — the notation table, 170 wave number tokens.
- `algebra-and-element-conventions.md` — the metric and the element conventions.

The new sentence to write, once, in the definition article:

> The wave number is $\nu=k/2\pi=1/\lambda$, the number of wavelengths per unit length, the spectroscopic wave number; the angular form $k=2\pi\nu$ is the one that enters phases and derivatives, and it is written only where those appear.

## 10. The Order of Operations

1. `the-three-wavenumbers-of-a-particle.md` alone. It is 558 tokens, the largest file, and it is the source of every shape. Nothing else starts until it is done and rendered.
2. The three convention articles: `operator-and-calculus-conventions.md`, `physics-units-and-common-elements-conventions.md`, `algebra-and-element-conventions.md`.
3. The ten heaviest consumers, 1 730 tokens: the five `wave-particle-duality-*` articles, `the-klein-gordon-equation-in-biquaternionic-form.md`, `klein-gordon-from-the-dirac-square-in-biquaternionic-form.md`, `the-proca-equation-massive-spin-1-in-biquaternionic-form.md`, `scalar-pair-creation-in-biquaternionic-form.md`, and the Lippmann–Schwinger article.
4. The remaining 318 files of `articles_physics`, by descending token count, in batches of about 40.
5. `articles_internal` last, because it defines derived objects, $w_i$, $u_i$, $\omega_i$, from the wave number that step 1 fixed.

## 11. The Tests

**Numeric invariance.** One script, run before and after each batch, on two particles: the electron at rest and the electron at $1\ \mathrm{MeV}$. It prints, from the migrated text alone: $\nu_m$, $\nu_t'$, $\nu_{\Phi}$, $\lambda_C$, $1/(2\pi\nu_m)$, $2\pi c\nu_m$, the d'Alembertian eigenvalue $4\pi^{2}\nu_m^{2}$, and the phase over a fixed displacement. Every number must equal the value computed from the pre-migration text to $10^{-12}$ relative. This is the only test that catches a missing $2\pi$, and it is the one that matters.

**The $2\pi$ audit.** Count `2\pi` corpus-wide. It is 6 227 today. The count must stay within a few per cent and must not fall: a fall means $2\pi$ factors were deleted rather than moved. A rise of exactly the number of wavelength sites is expected, since $\lambda_C=2\pi/k_m$ loses its factor while $1/k_m$ gains one.

**Structural.** $\tilde K$ 0; `k_m`, `k_\Phi`, `k_t`, `\vec k` 0 outside the keep-list; `\Upsilon` at least 1 329; every `\nu` followed by a subscript; `k_B` still 361; bare integer `$k$` unchanged.

**Render.** The KaTeX gate: 177 350 spans, 14 failures, the same 14 as the untouched baseline.

**Dimension.** Nothing changes dimension in this pass. $\nu$ is $\mathsf{L}^{-1}$ exactly as $k$ was; only its value changes, by $2\pi$. A span that ends with $\nu$ in $\mathsf{L}$ or $\mathsf{L}^{2}$ is an error introduced by the edit.

## 12. The Checks

Count with `-o`, so a line carrying three tokens counts three times; locate with `-n` and drop the `-o`.

```bash
# the element is retired
grep -rhoP '\\tilde\s*\{?K\}?' articles_physics --include='*.md' | wc -l             # want 0
# the coefficients are retired
grep -rhoP '(?<![a-zA-Z\\])k_\{?(m|\\Phi|t)(?![a-zA-Z])' articles_physics --include='*.md' | wc -l  # want 0
grep -rhoP '\\vec\{?\s*k\s*\}?' articles_physics --include='*.md' | wc -l            # want 0
# the new letter is present and never bare
grep -rhoP '\\nu(?![a-zA-Z])(?!_)' articles_physics --include='*.md' | wc -l            # want 0
grep -rhoP '\\Upsilon' articles_physics --include='*.md' | wc -l                        # want >= 1329
# the keep-list is untouched
grep -rhoP '(?<![a-zA-Z\\])k_\{?B' articles_physics --include='*.md' | wc -l           # want 361
# where the mistakes will be: a 2pi beside a nu
grep -rnoP '2\\pi\s*\\nu' articles_physics --include='*.md' | head                   # read each one
```

## 13. The Open Questions, Two Settled and Four Open

1. **Tilde or no tilde on $\nu$.** The spectroscopic letter is $\tilde\nu$, and the source the change is taken from writes it that way. The corpus's tilde means "element of the algebra", $\tilde\Xi$, $\tilde K$, $\tilde Q$, so a tilded scalar breaks that convention while fixing the collision with the neutrino. This file recommends the untilded $\nu$ with a mandatory subscript, and records $\tilde\nu$ as the alternative if the source's glyph wins.
2. **$\bar\lambda_m$ — settled, and settled against the symbol.** The barred length is dropped. It is neither a wavelength nor a symbol: the wavelength is the full turn, $\lambda_m=1/\nu_m=h/(mc)$, and one radian of the phase is the quotient $\lambda_m/(2\pi)=1/(2\pi\nu_m)$, written out where a radian is meant. No barred letter, no "reduced" adjective, no named length for the quotient. The rule is recorded in *Physics Units and Common Elements Conventions*, §*No reduced length, no reduced constant*, and every site in the internal tree and in the physics corpus was rewritten to it. The same ban covers the constant: $\frac{h}{2\pi}$ stays a factor written out, and it is never called the reduced Planck constant.
3. **$\kappa=-ik_m$.** One site in the shift of the Cauchy theory. It is a wave number and must take the $2\pi$. The other 2 260 $\kappa$ are curvature or coupling and stay.
4. **$k_{\mathrm{eu}}$ and $k_{\mathrm{hel}}$.** Euclidean momentum and helicity are wave numbers by dimension and by use, so the rule says they migrate. Their labels are Latin and the pattern is less obvious to a reader; they are 88 sites in a handful of articles.
5. **The running scale in the renormalization-group article.** One site, a momentum scale and not a wave number. It stays $k$ or it becomes $\mu$, and the choice belongs to that article.
6. **Whether the corpus keeps the word "reduced" at all — settled: no.** The angular form $2\pi\nu$ is not called the reduced wave number; it is the same number with the angle written out. The adjective is gone from the wave-number, length and constant vocabulary, and the plain words are *angular wave number*, *wavelength*, *one radian of the phase*, *the action of one radian*. The only survivors are the standard terms of other subjects: *reduced phase space*, *reduced density matrix*, *reduced trace*, *reduced matrix element*.

## 14. What This Pass Depends On

The index migration is finished: `\imath` 19 603, `\jmath` 8 592, 0 unbraced dotless subscripts, 0 spans mixing the old and new index letters. Without it $\nu$ would still be carrying the index role and this pass would be impossible. The two passes are independent in every other respect: the index pass changed letters in slots, this one changes a unit.

## Summary

**One substitution, one bookkeeping, one test that catches everything.** $k=2\pi\nu$ is a change of unit; the $2\pi$ moves, and the audit is the record of where it moved to.

- 10 944 wave number tokens in 332 of the 678 physics articles, plus 1 329 tokens of the element $\tilde K$ in 84 files, which becomes $\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}/h$.
- The keep-list is the safety of the pass: $k_B$ 361 sites, the integer $k$, the kaons, $K_0$, and 2 260 of the 2 261 $\kappa$.
- The pattern map is 21 shapes taken from one article and copied by the corpus; the rows that gain a factor are exactly the rows that carry an angle, a derivative or an angular frequency.
- Three passages state the opposite of the new convention and are rewritten, not searched and replaced; one heading inverts with them.
- Every table that quotes a $k$ is recomputed: 78 sites in 7 files with $\mathrm{m^{-1}}$, 5 with $\mathrm{m^{-2}}$, and the shell row is the arithmetic proof, a factor 39.478 in $k^{2}$.
- The tests are numeric ($10^{-12}$ relative, two particles), the $2\pi$ count (6 227 today, allowed to rise by the number of wavelength sites and never to fall), structural, render, and dimensional.
- Two of the six open questions are already settled against the tilded and the reducible spellings; the remaining four are listed in §13 for the author.

## Summary of Notation

| symbol | reading |
|---|---|
| $\nu=k/2\pi=1/\lambda$ | the spectroscopic wave number: waves per unit length, never bare |
| $k=2\pi\nu$ | the angular form, which enters phases and derivatives only |
| $\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}/h$ | the wave-number biquaternion, replacing $\tilde K_{\Phi}=2\pi\tilde P_{\Phi}/h$ |
| $\nu_m=mc/h$ | the mass wave number; its reciprocal is the Compton wavelength |
| $\nu_{\mathrm{neu}}$ | the neutrino, which keeps its roman label |
| $\kappa=-2\pi i\nu_m$ | the Cauchy shift, the only $\kappa$ that migrates |
| $2\pi$ | after the pass: the mark of an angle, a derivative or an angular frequency |
