# __Damaged Matrices: The Row Separator Written as a Control Space__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status.* Executed on 2026-11-30. The audit repaired $138$ row separators in $120$ matrix environments of $44$ files, all in `articles_physics`. The rescan returns $0$ in every matrix environment of the articles; the fenced snippets in this file quote the damaged source and are not part of the corpus count. It leaves $72$ control spaces in `cases`, `aligned` and `array` untouched, because those are spaces and not separators.

*What this file is for.* It records the fault, the evidence that it is a source fault and not a rendering fault, the full file list, the repair rule, and the check that closes the pass.

## 1. The Fault

**A row separator is two backslashes. The damaged source has one backslash and a space.** KaTeX reads `\ ` as a control space. A matrix environment accepts any number of entries in a row. The matrix parses, renders, and shows one long row. Nothing fails, so nothing reports.

**The example is *The AXF Matrices: Axis-Free, Integer Entries*.** The four unit arrays of the Pauli display were written on one source line each. The source before the repair is

```
L_{\mathrm{pau},\vec e_z}=\begin{pmatrix}-i&0&0&0\ 0&i&0&0\ 0&0&-i&0\ 0&0&0&i\end{pmatrix},
```

KaTeX reads four control spaces and prints a $1\times16$ row. The source after the repair is

```
L_{\mathrm{pau},\vec e_z}=\begin{pmatrix}-i&0&0&0\\ 0&i&0&0\\ 0&0&-i&0\\ 0&0&0&i\end{pmatrix},
```

and the display is now

$$
L_{\mathrm{pau},\vec e_z}=\begin{pmatrix}-i&0&0&0\\ 0&i&0&0\\ 0&0&-i&0\\ 0&0&0&i\end{pmatrix}.
$$

**The entries are unchanged and they are correct.** The time unit is $I_4$. The $\vec e_z$ array is diagonal. The $\vec e_x$ and $\vec e_y$ arrays are off-diagonal inside each of the two identical blocks:

$$
L_{\mathrm{pau},\vec e_x}=\begin{pmatrix}0&-i&0&0\\ -i&0&0&0\\ 0&0&0&-i\\ 0&0&-i&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_y}=\begin{pmatrix}0&-1&0&0\\ 1&0&0&0\\ 0&0&0&-1\\ 0&0&1&0\end{pmatrix}.
$$

The sentence "the arrays of the four units show the direction twice" is the article's reading of the Pauli display. It is not the fault. The fault is that the array was printed as one row.

## 2. The Signature of the Pass That Damaged It

**The separator survives where no space follows it.** The evidence is in the mixed matrices. *Matrix Representations and Conventions* had

```
...&0&0\ c&d&0&0\\0&0&a&b\\0&0&c&d...
```

The `\\` followed directly by `0` survived. The `\\` followed by a space became `\ `. *The Generalized Bloch Ball for Spin 1* had `0&-i&0\ i&0&-i\\0& i&0`: the first separator, followed by a space, lost a backslash; the second, followed by `0`, did not. The same signature appears in every file.

**The observed rule is `\\ ` to `\ `.** A string replacement removed one backslash from a separator only when a space followed. This is the sibling of the fault in `audit-damaged-formulas.md` §9: that pass repaired a single trailing backslash at the end of a line. This fault is inline. The separator sits in the middle of a source line, often inside an inline formula, and the row-count detector of §9 reads display blocks and line ends, so it did not see it.

**The class is silent twice.** The parser accepts the control space, and the row count of the matrix is not compared with the number of declared separators. A $4\times4$ matrix written as one row has the same entries and the same environment; only the shape is wrong.

## 3. The Census

| folder | separators | environments | files |
| --- | --- | --- | --- |
| `articles_physics` | $138$ | $120$ | $44$ |
| `articles_physics_simplified` | $0$ | $0$ | $0$ |
| `articles_maths` | $0$ | $0$ | $0$ |
| `articles_internal` | $0$ | $0$ | $0$ |
| the root menus | $0$ | $0$ | $0$ |

The `articles_internal` row excludes this file. The before-and-after snippets in §*1* and §*2* contain the damaged form on purpose, and a scan that includes them counts three pmatrix separators that are quotations and not formulas.

**The environments are `pmatrix` in $116$, `smallmatrix` in $1$ and `cases` in $3$.** The smallmatrix is the toy mass matrix in *The Theta Vacuum in Biquaternionic Form*. There is no `bmatrix`, `vmatrix`, `matrix` or `array` case.

**The damaged separators are not the $72$ legitimate control spaces.** `cases` carries $49$, `aligned` $19$, `array` $4$. In those environments the `\ ` separates a formula from `\text{...}` or pads a relation, as in `n\ \text{odd}`, `\text{and}\ A` and `\xrightarrow{\ f\ }`. A blanket search for `\ ` and replace by `\\` would corrupt all $72$. The pass is scoped by the environment and, in `cases`, by the row structure.

## 4. The Files

All paths are relative to `articles_physics/`.

| file | separators |
| --- | --- |
| *anyons-and-braid-statistics-in-biquaternionic-form* | $1$ |
| *bispinor-fields-and-the-fundamental-solution-of-the-generalized-maxwell-dirac-equation* | $9$ |
| *canonical-quantization-of-the-biquaternion-proca-field* | $1$ |
| *congruence-twistors-and-the-fields-they-generate* | $3$ |
| *contextuality-and-the-kochen-specker-theorem-in-biquaternionic-form* | $1$ |
| *custodial-symmetry-and-the-rho-parameter* | $2$ |
| *electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses* | $5$ |
| *exercise-boosting-a-four-velocity-and-rapidity-composition* | $2$ |
| *exercise-duality-rotation-and-the-riemann-silberstein-vector* | $3$ |
| *exercise-measuring-spin-along-an-arbitrary-direction* | $3$ |
| *exercise-quantum-channels-and-dephasing-in-m* | $3$ |
| *exercise-spin-precession-in-a-magnetic-field* | $1$ |
| *exercise-successive-measurements-of-spin* | $4$ |
| *exercise-the-electromagnetic-energy-momentum-tensor* | $5$ |
| *exercise-the-retarded-potentials-and-the-greens-function* | $1$ |
| *fermion-doubling-and-the-nielsen-ninomiya-theorem-in-biquaternionic-form* | $2$ |
| *fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem* | $2$ |
| *kramers-degeneracy-and-antiunitary-symmetry-in-biquaternionic-form* | $1$ |
| *matrix-representations-conventions* | $3$ |
| *maxwells-equations-in-the-biquaternionic-formulation* | $10$ |
| *meson-mixing-rare-decays-and-the-unitarity-triangle-as-a-closure-test* | $2$ |
| *mutually-unbiased-bases-and-the-biquaternion-algebra* | $1$ |
| *one-dimensional-scattering-in-biquaternionic-form* | $7$ |
| *quantum-physics-foundations-and-structure* | $3$ |
| *spin-1-2-quantum-physics-in-biquaternionic-form* | $5$ |
| *spin-1-condensates-and-the-spinor-order-parameter-in-biquaternionic-form* | $6$ |
| *spin-squeezing-and-the-tavis-cummings-model-in-biquaternionic-form* | $1$ |
| *squeezing-beyond-the-biquaternion-algebra* | $1$ |
| *the-axf-matrices-axis-free-integer-entries* | $16$ |
| *the-biquaternion-universe-as-an-improvement-of-the-quaternionic-quantum-theory* | $1$ |
| *the-complex-potential-of-a-self-dual-maxwell-field* | $1$ |
| *the-computational-cost-of-biquaternion-arithmetic* | $5$ |
| *the-conformal-group-in-biquaternionic-form* | $1$ |
| *the-generalized-bloch-ball-for-spin-1-in-the-biquaternion-framework* | $1$ |
| *the-higgs-mechanism-as-an-erasure-of-information-in-biquaternionic-form* | $1$ |
| *the-klein-paradox-in-biquaternionic-form* | $3$ |
| *the-majorana-representation-in-biquaternionic-form* | $3$ |
| *the-native-qubit-and-the-defining-module-of-the-biquaternion-algebra* | $3$ |
| *the-qutrit-problem-three-level-systems-outside-the-biquaternion-algebra* | $1$ |
| *the-schwinger-keldysh-formalism-in-biquaternionic-form* | $4$ |
| *the-seesaw-mechanism-and-majorana-mass-in-biquaternionic-form* | $5$ |
| *the-theta-vacuum-in-biquaternionic-form* | $3$ |
| *the-unstable-state-and-the-complex-energy-pole-in-biquaternionic-form* | $1$ |
| *twistor-theory-and-biquaternions* | $1$ |

**The three largest carriers are the AXF article, Maxwell and the bispinor article.** They are also the three where the shape loss is most visible: the AXF article prints the four unit arrays, Maxwell prints the field and current matrices, and the bispinor article prints the three $D^k$.

## 5. The Repair

**The rule is mechanical in the pmatrix family.** Inside a `pmatrix`, `bmatrix`, `Bmatrix`, `vmatrix`, `Vmatrix`, `matrix` or `smallmatrix` environment, replace a single backslash followed by a space and a non-space with two backslashes and the same space. In those environments every such `\ ` is a row separator, so no reading is needed. Leave every other character. The forms `\quad`, `\,`, `\;`, `\:` and `\!` are untouched, and an existing `\\` is untouched.

**The rule is structural in `cases`.** A `cases` environment carries both separators and control spaces, so the character alone does not decide. The pass replaces a candidate only when the replacement makes every row of the environment carry the same number of `&` and creates no empty row. Three candidates passed the test: *Contextuality and the Kochen–Specker Theorem*, *The Retarded Potentials and the Green's Function*, and *Mutually Unbiased Bases*. In *The Signed Adjoint on a Hermitian Module* the leading `\ \ ` were rejected: the environment is already consistent, and replacing one of them creates an empty first row. The $49$ legitimate `cases` spaces remain.

**The repair is idempotent.** A second run finds no single backslash before a space in the pmatrix family, and no candidate in `cases` passes the structural test.

**The repair does not choose an entry or a sign.** It restores a character the source declares and the page lost. Where a matrix holds a sign that could be wrong, the audit reads the matrix; it does not infer it from the separator.

## 6. The Verification

**The rescan is zero.** After the pass, a scan of the article folders returns $0$ single-backslash-space separators in every matrix environment, and the same $72$ control spaces outside them. The scan excludes this file's fenced quotations. The structural test on `cases` returns no candidate that would make the rows consistent.

**The row and column counts agree.** Every repaired matrix has the same number of columns in every row. Two mathematics matrices report a different count because they omit trailing empty cells around `\ddots`; neither was edited. The three repaired `cases` environments now have two rows of two columns each.

**No other matrix fault was found.** Every matrix environment in the article folders is closed, no row separator remains as a single backslash at a line end, and no matrix was left with an inconsistent column count except the two legitimate block matrices above.

**The key matrices were read.** The four AXF unit arrays, the five gamma arrays in the same article, the seesaw mass matrix, the block form in *Matrix Representations and Conventions*, the spin-1 $F_2$ matrix, and the Kraus matrices were examined after the repair. Each has the shape its surrounding text declares.

**The diff is only the separator.** The edit is $138$ substitutions, each `\ ` to `\\ ` inside a matrix environment. No entry, brace, delimiter or line break moved.

## 7. Suggested Strategy

**Add the inline form to the matrix detector.** For every matrix environment, count the declared separators `\\` and the rendered rows `<mtr`; a deficit is a fused row. Run the count on inline formulas as well as display blocks. The current §9 pass reads only a single backslash at the end of a display-block line, which is why this class survived it.

**Add the hard flag in the pmatrix family.** Inside a `pmatrix`, `bmatrix`, `Bmatrix`, `vmatrix`, `Vmatrix`, `matrix` or `smallmatrix`, a `\ ` followed by a non-space is not a space; it is a lost separator. Flag it, do not render it silently. The $72$ legitimate control spaces are all in `cases`, `aligned` and `array`, so the flag is safe in the pmatrix family.

**Apply the structural test in `cases`.** A `\ ` in `cases` is a separator only if the replacement equalizes the row widths and creates no empty row. The $49$ legitimate `cases` spaces fail that test. The flag alone is not safe there.

**Write matrices one row per line.** A separator at the end of a line is what the §9 detector reads. The inline form is what this pass had to find by reading. A row per line costs nothing and makes the row count visible in the source.

**Do not run a repository-wide replace.** The $72$ control spaces are the counterexample. The pass is defined by the environment, and in `cases` by the row structure, not by the character.

## Summary

The matrices were not wrong; the separators were. $138$ separators in $44$ files had lost one backslash, so the pages printed fused rows. The pass restores the separators, leaves the control spaces alone, and closes at zero.
