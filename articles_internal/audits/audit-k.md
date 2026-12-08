# __Migration $k$: The Space Index in the Physics Corpus__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **A plan, complete and measured, not executed.** No article has been touched: the counters pass today and the baseline is taken, but the ten passes of §8 have not been run.

*What the file is for.* It moves the space index from $\eta$ to $k$ in the physics and internal corpora, so that a physics subscript and a maths subscript become the same string. It is a whitelist and a set of decisions, because a global substitution of `\eta` by `k` corrupts the Minkowski metric, the shear viscosity and the 't Hooft symbols.

*The reader's contract, in five lines.*

1. **Never run a global `eta → k`.** Every conversion is a pattern from §4 or a family from §7, applied to one letter or one word at a time.
2. **The whitelist is exhaustive.** A form not in §4 is either a name of §5 or a family of §7, and it stays.
3. **`articles_external` is read-only, in every pass, without exception.** Its $\eta$ are quotations of other authors and none of them is an index.
4. **The maths corpus is the reference, not a target.** It is never edited; it is what the physics corpus is being aligned to.
5. **Copy both trees before pass 1.** `PLAN.md` forbids git, so there is no undo, and the copy is kept until `--post` reports 37/37.

## 1. The Rule, Stated Once

The physics corpus aligns on the maths rule, without exception:

> The space index runs over the three space letters, $\sum_{k\in\{x,y,z\}}$.
> — *Operator and Calculus Conventions* (maths)

> The space index is $\eta$, and $\nu$ is never an index. … no bare $k$ is a space index and no bare $k$ is a wave number.
> — *Physics Units and Common Elements Conventions*, §*A caution on $\nu$*

The second sentence is repealed. After the migration, in the physics corpus:

- the space index is $k$, running over $x,y,z$;
- the basis is $\vec e_k$;
- the sum is $\sum_{k\in\{x,y,z\}}$, spelled out with its set, as the maths rule requires;
- $\eta$ is no longer an index. It keeps the six scalar and array jobs listed in §4.

The maths corpus is not edited. It is the reference.

## 2. Why This Is a Slot Rename, Not a Ban on the Letter

$\eta$ holds two incompatible jobs in the physics corpus today. It is the space index in $\vec e_\eta$, and it is the Minkowski metric in $\eta_{\imath\jmath}$. Both appear in the same articles. Moving the index off $\eta$ fixes that overload as a side effect. The letter $\eta$ then means one thing only: the metric, plus the scalars of §4.

## 3. The Size of the Change

| Measure | physics | internal | external |
|---|---|---|---|
| articles | 678 | 92 | 891 |
| containing `\eta` | 457 | 31 | 41 |
| `\eta` occurrences | 8 519 | 217 | 161 |
| `\eta` in a direct subscript slot, $X_\eta$ | 6 050 | 112 | 7 |
| declaring $\eta=x,y,z$ | 25 | 0 | 0 |
| explicit index uses, $\vec e_\eta$ + $\sum_\eta$ + $\partial_\eta$ | 3 128 | 47 | **0** |

So two thirds of the physics corpus is touched, and the change is not one grep. The internal corpus is touched too, lightly: 47 explicit index tokens in 13 articles. The external corpus is not touched at all; §11 says why.

## 4. What Converts: The Whitelist

Every form below has an exact maths counterpart on its right. This is the whole point of the migration: after it, one string equals one string across the two corpora.

| Physics today | Count | Physics after | Maths counterpart |
|---|---|---|---|
| `\vec e_\eta`, `\vec e_{\eta}` | 2 089 | `\vec e_k` | `\vec e_k` 744 |
| `\sum_\eta`, with its braced, limited and set-valued variants | 867 | `\sum_{k\in\{x,y,z\}}` | 34 |
| `\partial_\eta` | 172 | `\partial_k` | `\partial_k` (8) |
| `e_\eta`, `\bar e_\eta` (not the vector unit) | 21 | `e_k` | `e_k` |
| `\gamma_\eta` | 108 | `\gamma_k` | `\gamma_k` (89) |
| `\sigma_\eta` | 178 | `\sigma_k` | `\sigma_k` (257) |
| `\epsilon_{ij\eta}` | 142 | `\epsilon_{ijk}` | `\epsilon_{ijk}` (16) |
| `\varepsilon_{ij\eta}` | 34 | `\varepsilon_{ijk}` | — |
| `\epsilon_{j\eta l}` | 28 | `\epsilon_{jkl}` | — |
| `\delta_{j\eta}`, `\delta_{a\eta}` | 93 | `\delta_{jk}`, `\delta_{ak}` | — |
| `S_{\Psi,\eta}` (spin projection) | 235 | `S_{\Psi,k}` | — |
| `e_\eta^2=-e_t`, `e_\eta^{2}=-e_t` | 201 | `e_k^2=-e_t` | 110 |
| $\eta=x,y,z$ declarations | 25 articles | $k=x,y,z$ | — |
| `\eta_{\eta l}` (metric, spatial slot) | 2 | `\eta_{kl}` | — |

The identity line is the clearest case. The corpus writes $\vec e_\eta^2=-e_t$ 307 times in physics and $\vec e_k^2=-e_t$ 158 times in maths. It is one identity written two ways.

**The mixed subscripts are the core of the pass.** 458 physics subscripts carry $\eta$ beside another spatial letter, and they are the reason the migration is not cosmetic: two spatial slots written with two letters must collapse into one.

| Subscript today | Count | Reading | After |
|---|---|---|---|
| `_{j\eta}` | 198 | two spatial slots | `_{jk}` |
| `_{j\eta l}` | 91 | three spatial slots | `_{jkl}` |
| `_{i\eta}` | 35 | two spatial slots | `_{ik}` |
| `_{\Psi,\eta,\lambda\jmath}` | 24 | label, space, 4-D | `_{\Psi,k,\lambda\jmath}` |
| `_{i\vec e_\eta}` | 17 | slot of a basis element | `_{i\vec e_k}` |
| `_{j\eta 0}`, `_{j, \eta}`, `_{i\eta l}` | 21 | space with time or comma | `_{jk0}`, `_{j,k}`, `_{ikl}` |
| `_{\imath\eta}`, `_{\eta\jmath}`, `_{\imath \eta}` | 16 | a 4-D letter beside a space letter | `_{\imath k}`, `_{k\jmath}` |
| `_{j<\eta}`, `_{5\imath\eta}`, `_{\eta\ne j}` | 11 | inequalities and labels | prose rule |
| rest | 45 | | |

The first three rows, 324 tokens, are the pass. In every one of them $\eta$ and a plain $i$ or $j$ stand for the same kind of slot, and after the migration they stand for the same letter. That is what "align the physics with the maths" means concretely: $\delta_{j\eta}$ and $\delta_{ij}$ and $\delta_{jk}$ become one spelling.

Beyond the table, 3 073 tokens sit on 38 further letters. The heaviest are $r_\eta$ 247, $p_\eta$ 247, $R_\eta$ 192, $A_\eta$ 179, $D_\eta$ 129, $q_\eta$ 123, $Q_\eta$ 120, $\pi_\eta$ 113, $x_\eta$ 68. Each becomes the same letter with a $k$: $p_k$, $A_k$, $\pi_k$.

## 5. What Must Not Convert

The whitelist is a whitelist and not "every $\eta$". These are $\eta$ in other jobs. About 160 tokens.

| Job | Form | Count | Example |
|---|---|---|---|
| Minkowski metric | `\eta_{\imath\jmath}`, `\eta_{\imath\imath}`, `\eta_{\jmath\jmath}`, `\eta_{\imath\jmath a}` | 32 | $\eta_{\imath\jmath}=\mathrm{diag}(-1,+1,+1,+1)$ |
| shear viscosity | `\eta_{\mathrm{sh}}`, `\eta_{\mathrm{shr}}` | 36 | $2\eta_{\mathrm{shr}}S_{ij}$ |
| inner conjugation | `\eta_C`, `\eta_T` | 28 | $F\mapsto\eta_C F^{\dagger}\eta_C^{-1}$ |
| polarization | `\eta_P` | 19 | |
| small parameters | `\eta_1`, `\eta_2`, `\eta_f`, `\eta_r`, `\eta_a` | 34 | $\eta_2=\theta\eta$, $\lvert\theta\rvert\ll1$ |
| ’t Hooft symbols | `\eta_{ab}`, `\eta_{ac}`, `\eta_{4\eta a}`, `\eta_{j\eta a}` | 9 | |
| metric with 4d slots | `\eta_{\lambda\lambda}` | 1 | see D4 |

Deleting or converting these breaks the physics. The migration must be applied pattern by pattern, from §3, never as a global `eta → k`.

## 6. The Collision: $k$ Is Already Occupied

$k$ is not free. It also carries a countable family, and the maths corpus carries the same overload: there $k$ is the space index in $\vec e_k$ and the base field in $k$-algebra, in 357 files.

| Form | Count | Articles | Job |
|---|---|---|---|
| bare `$k$` | 217 | 83 | rank, dimension, "for every $k$" |
| `$k$-th` | 101 | 49 | ordinal |
| `\sum_k` | 79 | 34 | sum over a family (or over space) |
| `\vec e_k` | 78 | 16 | **already the space index — conforms after the migration** |
| `2k` | 53 | 27 | arithmetic |
| `T^{(k)}` | 27 | 2 | tensor rank |
| `\omega_k` | 26 | 11 | mode frequency |
| `\lambda_k` | 23 | 2 | exponent |
| `U(k)` | 17 | 3 | dimension |
| `A_k` | 12 | 5 | mode weight |
| $\lvert k\rangle$ | 4 | 3 | Fock level |
| `x_k` | 3 | 2 | lattice site |
| `\rho_{kk}` | 2 | 2 | population |

Five of these are marked and cannot be confused with an index: $T^{(k)}$ (superscript), $U(k)$ (argument), $2k$ (arithmetic), $\lvert k\rangle$ (ket), $k$-th (prose). They stay.

The ambiguous cases are not one problem but five families, and each has a word available.

| Family | Today | Count | Reading |
|---|---|---|---|
| mode weight | $A_k$ | 13 | weight of mode $k$, in $\sum_{k,l}A_kG(\omega_k-\omega_l)A_l^{*}$ |
| mode frequency | $\omega_k$ | 25 | $\omega_k$ for a mode whose wave vector is $\vec\nu_\Phi$ |
| lattice site | $x_k$ | 6 | $k$-th slice of the time-sliced integral |
| Fock level | $\lvert k\rangle$, $\rho_{kk}$ | 4 + 2 | occupation of level $k$ |
| wave-number component | $k_\eta$ | 32 | $\partial/\partial r_\eta\mapsto ik_\eta$ in the Fourier articles |

The letter $n$ is not the answer, and my earlier D1 was wrong to say it was. $n$ is already taken twice over: $\omega_n=(2n+1)\pi/\beta$ is the Matsubara order, 118 sites in physics and 208 in maths, and $\lambda_n$ is 18 in physics and 195 in maths. A family moved onto $n$ collides with both.

## 7. The Decisions: The Long Subscript

Six rules, then the calls. The rules are the house style of this corpus already, not a new invention: `\mathrm` in a subscript runs at $\omega_{\mathrm{\ldots}}$ 129, $A_{\mathrm{\ldots}}$ 211, $x_{\mathrm{\ldots}}$ 67, $k_{\mathrm{\ldots}}$ 44, $\rho_{\mathrm{\ldots}}$ 1 584.

**R1.** A space slot is $k$, one letter, and it is the only single letter that stands for a direction.
**R2.** Every other count is a word, not a letter: $A_{\mathrm{mode},m}$, $\omega_{\mathrm{mode},m}$, $x_{\mathrm{site},n}$, $\rho_{\mathrm{Fock},n}$. The word names the family; the running letter after the comma carries no meaning and cannot collide.
**R3.** Two slots of different kinds are separated by a comma: $h_{t,k}$, $\nu_{\Phi,k}$, $S_{\Psi,k}$.
**R4.** Two spatial slots are written solid, with no comma: $\delta_{jk}$, $\epsilon_{jkl}$.
**R5.** A name stays a word: $\eta_{\mathrm{sh}}$, $\eta_C$, $\Xi_{\mathrm{sp},L}$, $\Gamma_{\mathrm{mod}}$.
**R6.** A ket keeps its letter, with the family word outside if the reading is not the Fock level: $\lvert n\rangle$, $\lvert n\rangle_{\mathrm{Fock}}$.

The ten families, each with its exact count. These are the only ten; anything else that carries a $k$ is marked or is a direction.

| # | Family | Today | Count | Target | Precedent in this corpus |
|---|---|---|---|---|---|
| 1 | mode weight | $A_k$ | 12 | $A_{\mathrm{mode},m}$ | `\mathrm{mode}` already used 9 times |
| 2 | mode frequency | $\omega_k$ | 26 | $\omega_{\mathrm{mode},m}$ | same word, same slot |
| 3 | slice index | $x_k$, $dx_k$, $x_{k+1}$ | 3 + 2 + 1 | $x_{\mathrm{site},n}$ | `\mathrm{site}` free, names the slice |
| 4 | Fock level | $\lvert k\rangle$ | 4 | $\lvert n\rangle$ | 21 $\lvert n\rangle$ already in physics |
| 5 | population | $\rho_{kk}$ | 2 | $\rho_{\mathrm{Fock},n}$ | `\mathrm{Fock}` used once |
| 6 | wave-number component | $k_\eta$ | 21 | $\nu_{\Phi,k}$ | $\nu_{\Phi,x},\nu_{\Phi,y},\nu_{\Phi,z}$ already in the conventions |
| 7 | sum over a family | $\sum_k$ | 79 | $\sum_{\mathrm{modes}}$ | a word, no running letter, no collision |
| 8 | tensor rank, dimension | $T^{(k)}$, $\mathrm{U}(k)$ | 44 | unchanged | superscript or argument, never a slot |
| 9 | Lyapunov direction | $\lambda_k$ | 23 | unchanged | $k$ is a real direction: $\sum_k\lambda_k$, $\lambda_k\vec{u_s}_k^2$ |
| 10 | basis-name coefficient | $k_\eta$ | 11 | unchanged | $\eta$ names a basis element: $k_\alpha\vec q+k_\beta\vec q^*+k_\zeta N+k_\eta\bar N$ |

Three words are banned as labels, and the reason is arithmetic, not taste. `\mathrm{phy}` and `\mathrm{phys}` are 0 and 8: a truncation is not a word this corpus uses, so write the full word. `\mathrm{mod}` is 283 in physics and 269 in maths and already means "modified" or "modular", so it cannot mean "mode": write `\mathrm{mode}`.

The internal corpus adds two corrections, and they are why it is not a copy of the physics pass.

$k$ there is sometimes a genuine component: $\langle x,y\rangle=\sum\bar x_ky_k$ and $q_k=x_k$, 3 tokens. Those stay $x_k$, because after the pass $k$ is the space index and that is exactly what they are.

$\lambda_k$ there is the Gell-Mann family, $i\lambda_k$ for the eight matrices, 5 tokens, with $\sum_k\lambda_k=\operatorname{tr}X$. That is a family label, not a direction, and the same string means a direction in physics. Recommended: $\lambda_{\mathrm{GM},m}$. It is the only place where the two corpora disagree on what $k$ means, so it is worth a sentence in the internal article.

**D1 — withdrawn.** The family label does not move to $n$ and does not move anywhere. Each family gets its word, by R2. This is cheaper than D1 was: 46 tokens gain a word instead of 43 tokens changing letter, and nothing new is occupied.

**D2 — plain letters for three spatial slots, dotless for four.** $\epsilon_{ij\eta}\to\epsilon_{ijk}$ (142), $\varepsilon_{ij\eta}\to\varepsilon_{ijk}$ (34), $\epsilon_{j\eta l}\to\epsilon_{jkl}$ (28), $\delta_{j\eta}\to\delta_{jk}$ (93), and the 458 mixed subscripts collapse to one letter: $_{j\eta}\to_{jk}$ (198), $_{j\eta l}\to_{jkl}$ (91), $_{i\eta}\to_{ik}$ (35). Four slots stay dotless, $\epsilon_{\imath\jmath\rho\sigma}$ (109). Arity decides, not taste.

**D3 — no $\lambda$ in any index slot.** The twelve spellings that carry it, 124 tokens, all resolve to $\epsilon_{ijk}$ or $\epsilon_{\imath\jmath\rho\sigma}$.

**D4 — $\eta_{\lambda\lambda}\to\eta_{\rho\rho}$.** One token, a metric with two 4-D slots. Never $k$.

**D5 — $k_\eta\to\nu_{\Phi,k}$, not $k_k$.** $k_\eta$ is a wave number: the Fourier articles write $\partial/\partial r_\eta\mapsto ik_\eta$. The convention paragraph says a wave number is $\nu$ and gives the component spelling as $\nu_{\Phi,\imath}$, "with $\nu_{\Phi,x},\nu_{\Phi,y},\nu_{\Phi,z}$ the three components of $\vec\nu_\Phi$". So $k_k$ would break two rules at once, the one that bans $k$ as a wave number and the one that makes a component a $\nu$. 21 tokens in the seven Fourier articles. The 11 tokens in *The Chiral Algebra…* are coefficients named after a basis element, $k_\alpha\vec q+k_\beta\vec q^*+k_\zeta N+k_\eta\bar N$, and they stay.

**D6 — $h_{0\eta}\to h_{t,k}$, with the comma.** The time slot is $t$ (the corpus writes $h_{t\ldots}$ 73 against $h_{0\ldots}$ 28), and R3 puts a comma between the two kinds. Eight tokens in physics, four in internal. The same display in $F$ mixes $0$ and $t$ ($F_{0\eta}$ 18, $F_{t\eta}$ 12) and becomes $F_{t,k}$.

**D7 — the internal corpus keeps its four names.** 217 tokens, 31 articles, one family changes.

| Token | Site | Call |
|---|---|---|
| $\eta_j\to\eta_k$ | *The Rotations…*, 2 tokens | convert: $\eta$ is a frame vector there, so $\eta_t,\eta_k$ matches $e_t,\vec e_k$ |
| $\eta_t,\eta_x,\eta_y,\eta_z$ | same, 6 tokens | untouched: $t,x,y,z$ are already the letters |
| $\eta=e/(mc^2)$ | *How Takabayasi…*, 3 tokens | keep: that article's notation table already lists it beside $\eta_{\imath\jmath}$, lines 462 and 481 |
| $\eta=10^{-4}$, admixture | *The Two Integrals…*, 4 tokens | keep: a scalar amplitude, no slot |
| $\eta_C=i\gamma_2$ | *The Non-Hermitian Adjoint…*, 1 token | keep: a name |

**D8 — the external corpus is not touched, ever.** 161 tokens, zero indices, all quotations of other authors.

**D9 — $\lambda_k$ is not touched.** 23 tokens, 22 of them in *The Lyapunov Exponent…*, where $k$ is the direction: $\sum_k\lambda_k$, and $\lambda_k\vec{u_s}_k^2$ in the weighted average. That is the exponent along direction $k$, which is what R1 says a $k$ subscript means. The one token in the conventions paragraph is the sentence being rewritten in pass 1.

## 8. The Execution Order: Ten Passes

Ten passes. After each, `python3 /tmp/k-migration/check-k.py --post` must improve and never regress a row.

| Pass | Files | Tokens | Exact source → target |
|---|---|---|---|
| 1. conventions | 3 | 3 | the three sentences that declare $\eta$ the index |
| 2. basis | 330 + 13 | 2 089 + 28 | `\vec e_\eta` → `\vec e_k` |
| 3. sums | 193 + 6 | 867 + 13 | `\sum_\eta` → `\sum_{k\in\{x,y,z\}}` |
| 4. derivatives | 40 + 5 | 172 + 6 | `\partial_\eta` → `\partial_k` |
| 5. components | 330 | 3 073 | one host letter per pass, so a mistake is one letter wide |
| 6. signs and deltas | 80 | 239 + 458 | three slots plain `ijk`, four slots dotless `ıȷρσ` |
| 7. fractions and metrics | 40 | 4 | `\eta_{\eta l}` → `\eta_{k l}`, `\eta_{\lambda\lambda}` → `\eta_{\rho\rho}` |
| 8. family words | 45 | 46 + 79 | families 1–5 and 7 of §6 |
| 9. wave-number components | 7 | 21 | `k_\eta` → `\nu_{\Phi,k}`; the 11 names stay |
| 10. pages and internal names | 3 + 1 | 7 + 2 | the menus, then $\eta_j\to\eta_k$ |

Passes 2 to 9 run on `articles_physics` first, then on `articles_internal`, where the same patterns apply with the two corrections of §6: internal $x_k$ stays, internal $\lambda_k$ becomes $\lambda_{\mathrm{GM},m}$.

Nothing runs as a global `eta → k`. Every pass is a pattern from §3 or a family from §6, applied to one letter or one word at a time.

## 9. The Verification: 37 Gates

The gates are exact integers, and they live in a script, not in a comment. `/tmp/k-migration/check-k.py` holds 37 rows; each row is a labelled regex, a corpus, a count before and a count after.

```bash
python3 /tmp/k-migration/check-k.py --pre    # 37/37 must match, today
python3 /tmp/k-migration/check-k.py --post   # 37/37 must match, after the last pass
```

`--pre` passes now. That is the guarantee: the baseline is measured, not asserted, and a single drift stops the run with `FAIL` on the row. The arithmetic links the two columns: a retired form drops to 0, its target gains every token of its source, and a kept form is identical in both columns.

| Row | Before | After |
|---|---|---|
| `\vec e_\eta` | 2 089 | 0 |
| `\vec e_k` | 78 | 2 167 |
| `\sum_\eta` | 867 | 0 |
| `\sum_{k\in\{x,y,z\}}` | 0 | 867 |
| `\partial_\eta` | 172 | 0 |
| `\partial_k` | 8 | 180 |
| `\epsilon_{...\eta...}` | 239 | 0 |
| `A_k` / `A_{\mathrm{mode}}` | 12 / 0 | 0 / 12 |
| `\omega_k` / `\omega_{\mathrm{mode}}` | 26 / 0 | 0 / 26 |
| `x_k`, `dx_k`, `x_{k+1}` / `x_{\mathrm{site}}` | 6 / 0 | 0 / 6 |
| `\rho_{kk}` / `\rho_{\mathrm{Fock}}` | 2 / 0 | 0 / 2 |
| `\lvert k\rangle` / `\lvert n\rangle` | 4 / 21 | 0 / 25 |
| `k_\eta` (component) / `\nu_{\Phi,k}` | 21 / 0 | 0 / 21 |
| `k_\eta` (name) | 11 | 11 |
| `\lambda_k` physics | 23 | 23 |
| `\eta_{\imath\jmath}` | 17 | 17 |
| `\eta_{\mathrm{sh...}}` | 36 | 36 |
| internal `\vec e_\eta` → `\vec e_k` | 28 → 168 | 0 → 196 |
| internal `\sum_\eta` | 13 | 0 |
| internal `\partial_\eta` → `\partial_k` | 6 → 1 | 0 → 7 |
| internal `\eta_j` → `\eta_k` | 2 → 0 | 0 → 2 |
| internal `\eta=e/(mc^2)`, `\eta_C` | 1, 1 | 1, 1 |
| internal `\lambda_k` | 5 | 5 |
| external `\eta` | 161 | 161 |
| pages `\vec e_\eta` | 7 | 0 |

Two checks stay manual, because no regex reads a thesis: no display may mix $\vec e_k$ with $\vec e_\eta$, and no article may use $k$ as a direction and as a family label in the same display. Both are caught by reading the 20-article sample that the KaTeX check already touches.

## 10. The Risks

The migration is not reversible by one command: it is a rename of one slot of one letter, applied to 6 050 tokens in 457 articles, and its correctness depends on a per-pattern whitelist. A global substitution of `\eta` by `k` corrupts the Minkowski metric, the shear viscosity and the ’t Hooft symbols, and is not an acceptable shortcut.

It also forces D1. After step 5 the letter $k$ names two things in physics, a direction in space and a countable family, exactly as it already does in maths where it is both the space index and the base field. The migration can align with maths on the index and copy maths on the overload, or align on the index and repair the overload in both corpora. That second choice is a second migration and is out of scope here.

## 11. The Internal Corpus

`articles_internal` is included in the migration. It is 92 articles, 31 carry $\eta$, 217 tokens, and it inherits the physics conventions without restating them: no internal article declares the space index. It converts as the physics corpus does, with three names that it does not.

**What converts — 46 explicit tokens and about 100 components.**

| Form | Count | Where |
|---|---|---|
| `\vec e_\eta`, `\vec e_{\eta}` | 28 (26 unbraced) | 13 articles |
| `\sum_\eta`, `\sum_{\eta}`, `\sum_{\eta=1}^{3}`, `\sum_{\eta=x,y,z}` | 13 | 6 articles |
| `\partial_\eta` | 5 | the two-integrals, the eikonal inventory |
| `\pi_\eta`, `E_\eta`, `H_\eta`, `q_\eta`, `p_\eta`, `\bar h_{\eta\eta}`, `\tilde S_{\Psi,\eta}`, `\gamma_\eta`, `\Gamma_\eta`, `R_\eta` | ~100 | throughout |

The internal corpus also carries tensors whose time slot is written $0$: $h_{0\eta}$, $h_{\eta l}$, $\Pi_{i\eta}$, $P_{ij,\eta l}$. The spatial slot converts; the $0$ does not. See D6.

**What does not convert — 4 distinct names, 14 tokens.**

| Name | Form | Site |
|---|---|---|
| the charge-to-mass ratio $\eta=e/(mc^{2})$ | `-\eta F_{\imath\jmath}`, `\eta=e/(mc^2)` | *How Takabayasi Built the Dirac Fluid*, lines 129, 132, 481 |
| the frame vector $\eta$ | `\eta_t\eta_x\eta_y\eta_z`, `\eta_j\Omega=-\Omega\eta_j`, `\mathrm{Ad}^{\alpha}_{\Omega}(\eta)=-\eta` | *The Rotations, the Boosts and the Groups*, 17 tokens |
| the admixture amplitude $\eta=10^{-4}$ | `2\eta\cos(\Delta\nu x)`, `2\pi^{2}\eta^{2}(\Delta\nu)^{2}` | *The Two Integrals…*, lines 276–284 |
| the conjugation matrix $\eta_C$ | `\eta_C=i\gamma_2` | *The Non-Hermitian Adjoint…* |

Two of these are worse than the physics ones.

In *How Takabayasi Built the Dirac Fluid* the same article writes $\eta=e/(mc^{2})$ at line 129 and the metric $\eta_{\imath\jmath}=\mathrm{diag}(+1,-1,-1,-1)$ at line 462. The letter already means two things inside one file, and the migration neither causes nor fixes that. It must leave both.

In *The Rotations, the Boosts and the Groups* the letter $\eta$ is a *vector of the envelope*, and $\eta_j$ is its $j$-th member. Converting $\eta_j$ to $\eta_k$ would be correct for the index and would leave a vector whose space parts are labelled $k$ while its name is $\eta$. The honest fix is to rename the vector, for example to $u$ or $\ell$, and then write $u_j$. That is a name change inside an article, and it is not in scope unless you add it as a decision.

**The internal corpus is already half-migrated on the letters.** 142 plain $i$/$j$ subscript tokens, `\delta_{ij}` 18, `\epsilon_{ijk}` 6. It is the only corpus where the old plain spellings and the new dotless ones sit next to a space index that is still $\eta$. The $k$ pass must not convert those plain spellings; they belong to D2.

## 12. The External Corpus Is Excluded

`articles_external` holds 891 articles, 41 carry $\eta$, 161 tokens, and **not one of them is a space index**: no $\vec e_\eta$, no $\sum_\eta$, no $\partial_\eta$, no sign symbol with $\eta$ in a slot. What the 161 tokens are:

| Role | Example | Source |
|---|---|---|
| Minkowski or extra-dimensional metric | $\eta^{\mu\nu}=\mathrm{diag}(1,-1,-1,-1)$ | Gresnigt, Blanke, Do we understand the internal space |
| meson $\eta$, $\eta'$ | $m_\eta$, $\eta\to\gamma\gamma$ | Takabayasi, Gherghetta |
| a coupling or scan parameter | $\eta=0.21$, $\xi=\lambda M/\eta m$ | Aulakh |
| conformal time | $ds^{2}=a^{2}(\eta)(d\eta^{2}-d\vec x^{2})$ | Addazi |
| an efficiency | $\eta=W/Q_{in}$ | Visser, heat engines |
| a noise or source field | $\eta(\vec x,t)$ | Visser, effective potential |
| an auxiliary vector with $\xi$ | $\xi_\mu$, $\eta_\mu$ | Takabayasi, relativistic mechanics |

These are other authors' papers, quoted. Their typography is not ours to change, and none of them conflicts with the new rule, because none of them uses $\eta$ as an index. Migrating them would be an edit to a quotation and would break the citation.

The rule for the agent is one line: `articles_external` is read-only, in every pass, without exception.

## 13. How to Run It

The plan is complete. The counters pass. Nothing else needs a decision.

```bash
python3 /tmp/k-migration/check-k.py --pre      # 37/37, the baseline
cp -a articles_physics articles_internal /tmp/k-backup/
python3 /tmp/k-migration/check-k.py --post     # after each pass, must reach 37/37
```

The ten passes are §7. The whitelist is §3. The families are §6. The retirements are §4. The corpus boundaries are §10 and §11. The only judgement left inside a pass is buried in the prose, and each such case is named where it occurs: 79 $\sum_k$, the 458 mixed subscripts, the 11 $k_\eta$ names, and internal $\lambda_k$.

**What to expect from the first run.** Passes 2 to 4 are mechanical and should clear 3 128 tokens without a single manual read. Passes 5 and 6 are the long tail. Passes 8 and 9 are 46 tokens in 45 files and are the only ones where a wrong call is plausible rather than impossible.

**The one risk that is not about notation.** `PLAN.md` forbids git. There is no undo. Copy the trees before pass 1 and keep the copy until `--post` reports 37/37.

## Summary

**One slot, two corpora, one whitelist.** The space index is $k$, running over $x,y,z$; $\eta$ keeps the metric and the scalars, and the maths corpus is the reference that decides the spelling.

- 6 050 $\eta$ stand in a direct subscript slot in 457 physics articles, out of 8 519 occurrences; 3 128 are explicit index uses, and 458 are mixed subscripts that collapse to one letter.
- The whitelist of §4 gives every conversion an exact maths counterpart, so that after the pass one string equals one string across the two corpora.
- The keep-list of §5 is what a global substitution destroys: the Minkowski metric, the shear viscosity, the inner conjugation, the polarization, five small parameters and the 't Hooft symbols, about 160 tokens.
- $k$ is already occupied by ten families, and D1 is withdrawn: each family takes a word, not a letter, because $n$ collides with the Matsubara order and the letters are all spent.
- Ten passes, 37 gate rows, and a baseline that already reads 37/37; the judgement is confined to 46 tokens in 45 files.
- The external corpus is never touched: 161 tokens, none of them an index, all of them quotations.
- The pass is not reversible, and the only protection is a copy of both trees taken before pass 1.

## Summary of Notation

| symbol | reading |
|---|---|
| $k$ | the space index, running over $x,y,z$; never a family label after the pass |
| $\vec e_k$ | the basis vector of the space direction $k$ |
| $\eta$ | after the pass: the Minkowski metric, a viscosity, a conjugation, a polarization, a small parameter |
| $\eta_{\mathrm{sh}}$ | the shear viscosity, a name and not a slot |
| $A_{\mathrm{mode},m}$ | a family weight: the word names the family, the letter after the comma carries no meaning |
| $\nu_{\Phi,k}$ | the wave-number component along $k$ |
| $\lambda_{\mathrm{GM},m}$ | the Gell-Mann family, internal corpus only |
| 37/37 | the gate count that must hold before and after every pass |
