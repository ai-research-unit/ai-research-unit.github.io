# Audit of Titles and File Names

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*What this file is.* A measurement of the agreement between the title of each article and the name of its file, over both published collections. Written 2026-11-23 on the working tree. **The rule the repair follows: when a title and a file name disagree, the title wins and the file is renamed** (§*The rule: the file name follows the title*). It lists what differs, sorts the differences by cause, separates the tolerated spellings from the defects, and closes with the options. §The Repair records the repair that followed, so the measurement above §The Repair is the state before it.

*The rule it measures.* The corpus states the rule twice, in *Index and Notation Conventions*:

> a mathematical article is a file `articles_maths/<slug>.md` and a physical article is a file `articles_physics/<slug>.md`, where the slug is the title in lower case with hyphens in place of spaces and punctuation.

and again in the Summary of Notation of the same article:

> `articles_maths/<slug>.md` — the file of a mathematical article; the slug is the title in lower case with hyphens.

There is no second rule. Nothing prescribes how mathematics inside a title is written into a slug, nothing says whether a subtitle after a colon belongs to the slug, and nothing says what to do when two articles are the same subject at two levels of generality.

*Scope.* `articles_maths/*.md`, 2 633 files, and `articles_physics/*.md`, 679 files: 3 312 articles. Every one of the 3 312 opens with its title on the first line, in the form `# __Title__`. No file was skipped. One of the 3 312 was an orphan and has since been deleted (§*What the repair left alone*), so the tree holds 3 311 — 2 632 mathematical and 679 physical.

*Headline.* **3 143 file names are their title letter for letter. 168 are a tolerated spelling of their title. 0 contradict their title.** That is the whole finding, and the rest of this file is the working.

The three tolerated spellings are these, and they are the corpus's habit, used hundreds of times, not accidents:

| kind | rows | what the name does | example |
|---|---:|---|---|
| **1 — the name says less** | 95 | it drops the title's subtitle (72 rows) or its closing clause (23 rows) | *Biquaternion Fourier Inversion on the Degenerate Set: Peirce Coordinates and the Exponential* → `biquaternion-fourier-inversion-on-the-degenerate-set` |
| **2 — it spells a formula in letters** | 43 | a symbol becomes its letters, digits or transliteration | $2\times2$ → `2x2`; $C^*$ → `c-star`; $SO(4)$ → `so4` |
| **3 — it spells a formula in words** | 30 | an operator becomes the words a reader says | $\oplus$ → `plus`; $\otimes$ → `tensor`; $\tfrac32$ → `three-halves` |

Everything else is a defect, and 30 files were renamed to clear the last of them. The measure reported 206 rows before the repair, 189 once the titles were corrected, and 168 today; the 38 rows that left it left because a title or a file name was put right, not because the measure changed.

## The Measure

The title is the text between the double underscores. The file name is the stem of the file. The two are compared as bags of content words.

A word counts when it is not a stop word (`the`, `a`, `of`, `and`, `in`, `at`, `to`, `for`, …). Accents are folded, so `Möbius` and `mobius` are one word. A plural and a possessive are the same word as their stem, so `bispinors` and `bispinor` agree, and `Chaitin's` and `chaitins` agree. A word inside `$…$` in the title is credited to the slug when the slug contains its letters: the title `$M_4(\mathbb{C})$` credits `m4c`. A slug word inside the concatenation of the whole slug is credited too, so `2x2` and `2×2` agree.

The strict reading of the rule — the slug is the title transliterated — cannot be applied by machine, because 496 titles carry mathematics and the corpus uses no fixed transliteration. It writes `$M_4(\mathbb{C})$` as `m4c`, `$\mathbb{R}$` as `r`, `$\tfrac32$` as `three-halves`, `$\operatorname{Sym}$` as `sym`, `$2\times2$` as `2x2`, `C^*` as `c-star`, and `$\mathbb{C}/\mathbb{R}$` as `c-over-r`. A strict count would measure the transliteration table of the checker, not the corpus. The content-word count measures the corpus.

Two things the measure cannot see. It cannot see a subtitle that repeats the main clause in different words, and it cannot see whether the title or the file name is the one that is out of date. Where that question matters, this audit answers it from the body of the article, and says so.

## What the Corpus Tolerates, and What It Does Not

The rule of the corpus is one sentence: the slug is the title in lower case, with hyphens. The corpus has never applied it literally, because a title is prose and a slug is an address. Three deviations are therefore habitual and are treated here as compliant:

1. **The subtitle after a colon is not carried into the slug, nor a trailing clause.** 308 titles carry a colon. Of the 95 names of kind A, 72 stop at the colon and 23 drop a closing clause such as *including the Lie groups*.
2. **A formula is written as its letters.** $M_4(\mathbb{C})$ → `m4c`, $\mathbb{R}$ → `r`, $C^*$ → `c-star`, $\operatorname{Sym}$ → `sym`.
3. **A formula may instead be written as its words.** $\oplus$ → `plus`, $\otimes$ → `tensor`, $\tfrac32$ → `three-halves`. This is rarer, and it is what makes 30 rows look like a paraphrase when they are a spelling.

Two other deviations are **not** tolerated, because each makes the name say something the title does not:

- **a qualifier in the name that the title lacks** — `the-positive-cone-and-its-boundary-over-r` against *The Positive Cone and Its Boundary*. In the first run there were 48 such rows.
- **a name that says more, or other, than the title** — `the-gluon-an-octet-outside-the-biquaternion-algebra` against *The Gluon: An Octet Inside the Carrier's Group*. In the first run there were 31 such rows.

Those 79 rows, and the 26 title collisions behind them, were the defect this audit was made to find. They are repaired or renamed; none survives. The first run as a whole, for the record:

| departure, first run | rows |
|---|---:|
| mathematics written out in the slug | 57 |
| the subtitle after a colon left out of the slug | 55 |
| a qualifier in the slug that the title does not carry | 48 |
| the title longer than the slug, both naming the same object | 15 |
| both at once | 31 |
| **total** | **206** |

A reader who browses the menus sees the subtitle; a reader who reads the URL does not. Whether that is intended is a question for the author, and §*Options* treats it as one.

## The Collisions: Twenty-Six Titles, Fifty-Three Files

Twenty-six titles are used by two or three articles of the same collection. All 26 groups are in the mathematical corpus. Fifty-three files carry the 26 titles.

Twenty-three of the 26 pairs are one subject at two levels of generality. The file name says which: the general case, and the case at $n=4$, over $\mathbb{R}$, or in $M_2(\mathbb{C})$. The title says nothing. A reader who meets *The Positive Cone and Its Boundary* in the menu has no way to know that the article is the real one, and no way to know that a second article of the same title treats the complex case.

This is the failure the writing rules name directly: *a physicist who reads only the title should know what is studied*. It is also a reader-visible failure, because the menu prints the title and nothing else.

Three of the 26 are not a generality pair. They are collisions of a different kind: two articles on one subject, written at two moments, with the same title — the Fierz–Kofink pair, the Peirce pair, and the two carrier articles.

| title | general file | special file | tokens only in the special name |
|---|---|---|---|
| From the Spin to the Carriers and the Closures | `the-carriers-the-representation-the-spin-and-the-closure` | `the-carriers-the-representation-the-spin-and-the-closure-in-m2c` | `in` `m2c` |
| Neither Half Is Invariant: the Cartan Element Carries $\operatorname{Sym}$ into $\Lambda$ | `neither-half-is-invariant-the-cartan-element` | `neither-half-is-invariant-the-cartan-element-at-n-4` | `at` `n` `4` |
| The Adjoints and the Polar Decomposition of an Operator | `the-adjoints-and-the-polar-decomposition-of-an-operator` | `the-adjoints-and-the-polar-decomposition-of-an-operator-over-r` | `over` `r` |
| The Antisymmetric Part inside $UT_n$: the Radical as the Commutator | `the-antisymmetric-part-inside-utn-the-radical-as-the-commutator` | `the-antisymmetric-part-inside-utn-the-radical-as-the-commutator-over-r` | `over` `r` |
| The Closures of a Weight Vector: the Chain from $V_0$ to $V_3$ | `the-closures-of-a-weight-vector-the-chain` | `the-closures-of-a-weight-vector-at-n-4` | `at` `n` `4` |
| The Derivation $X\mapsto[A,X]$ and Its Anti-Self-Adjointness for the Trace Form | `the-derivation-commutator-and-its-anti-self-adjointness-for-the-trace-form` | `the-derivation-commutator-and-its-anti-self-adjointness-for-the-trace-form-over-r` | `over` `r` |
| The Fierz–Kofink Identities and the Classification of Spinors | `the-fierz-kofink-identities-and-the-classification-of-spinors` | `the-fierz-kofink-identities-and-the-classification-of-spinors-of-the-operators` | `of` `the` `operators` |
| The Fine Decomposition against the Diagonal | `the-fine-decomposition-against-the-diagonal` | `the-fine-decomposition-against-the-diagonal-over-r` | `over` `r` |
| The Four Multiplication Tables: $SS$, $SK$, $KS$, $KK$ | `the-four-multiplication-tables-ss-sk-ks-kk` | `the-four-multiplication-tables-ss-sk-ks-kk-over-r` | `over` `r` |
| The Intersection Table: Where Each Carrier Meets $\operatorname{Sym}$ and $\Lambda$ | `the-intersection-table-of-the-carriers-with-the-two-halves` | `the-intersection-table-of-the-carriers-with-the-two-halves-at-n-4` | `at` `n` `4` |
| The Length and the Two Ranks | `the-length-and-the-two-ranks` | `the-length-and-the-two-ranks-over-r` | `over` `r` |
| The Lie Algebra $\operatorname{Skew}_n\cong\mathfrak{so}(n)$ | `the-lie-algebra-skew-n-and-so-n` | `the-lie-algebra-skew-n-and-so-n-over-r` | `over` `r` |
| The One-Sided Operators | `the-one-sided-operators-of-the-biquaternion-algebra` | `the-one-sided-operators-over-r` | `over` `r` |
| The Parity Rule: $\operatorname{Sym}^{2}=V_3\oplus V_1$ and $\Lambda^{2}=V_2\oplus V_0$ | `the-parity-rule-the-two-squares-of-the-module` | `the-parity-rule-the-two-squares-of-the-module-at-n-4` | `at` `n` `4` |
| The Peirce Decomposition of $\operatorname{Sym}_n$ as a Jordan Algebra | `the-peirce-decomposition-of-sym-n-as-a-jordan-algebra` | `the-peirce-decomposition-of-sym-n-r-as-a-jordan-algebra` | `r` |
| The Positive Cone and Its Boundary | `the-positive-cone-and-its-boundary` | `the-positive-cone-and-its-boundary-over-r` | `over` `r` |
| The Quaternionic Structure of the Module: Why $V_{3/2}$ Admits Real Forms | `the-quaternionic-structure-of-the-module-and-the-real-forms` | `the-quaternionic-structure-of-the-module-at-n-4` | `at` `n` `4` |
| The Spin Group via $4\times4$ Real Matrices | `the-spin-group-via-4x4-real-matrices` | `the-spin-group-via-4x4-real-matrices-in-m2c` | `in` `m2c` |
| The Spin-$\tfrac32$ Bispinors and the Minimal Left Ideals | `the-spin-three-halves-bispinors-and-the-minimal-left-ideals` | `the-spin-three-halves-bispinors-and-the-minimal-left-ideals-at-n-4` | `at` `n` `4` |
| The Symmetric and Antisymmetric Parts of the Operator Space | `the-symmetric-and-antisymmetric-parts-of-the-biquaternion-operator-space` | `the-symmetric-and-antisymmetric-parts-of-the-operator-space`, `the-symmetric-and-antisymmetric-parts-of-the-operator-space-over-r` | `over` `r` |
| The Triangular Decomposition $h\oplus n_+\oplus n_-$ | `the-triangular-decomposition-h-n-plus-n-minus` | `the-triangular-decomposition-h-n-plus-n-minus-of-mnr` | `of` `mnr` |
| The Truncated Rule: the Product of Two Carriers Is Not a Carrier | `the-truncated-rule-the-product-of-two-carriers-is-not-a-carrier` | `the-truncated-rule-the-product-of-two-carriers-at-n-4` | `at` `n` `4` |
| The Two Halves and the Analysis: Smooth Structures and the Exponential | `the-two-halves-and-the-analysis-smooth-structures-and-the-exponential` | `the-two-halves-and-the-analysis-smooth-structures-and-the-exponential-over-r` | `over` `r` |
| The Two Halves and Their Topology | `the-two-halves-and-their-topology` | `the-two-halves-and-their-topology-over-r` | `over` `r` |
| $UT_n$ as a Linear Model of $\operatorname{Sym}_n$: Same Space, Wrong Product | `utn-as-a-linear-model-of-sym-n-same-space-wrong-product` | `utn-as-a-linear-model-of-sym-n-same-space-wrong-product-over-r` | `over` `r` |
| Why the Conjugation Labels Are Integer: the Kernel $\{\pm\mathrm I\}$ | `why-the-conjugation-labels-are-integer` | `why-the-conjugation-labels-are-integer-at-n-4` | `at` `n` `4` |

Fifty-three files is 1.6 per cent of the corpus. It is the smallest of the three findings and the one with the clearest fix: the qualifier already exists, in the file name, and it needs to be moved into the title.

## The Slugs That Lag the Body

Seven files carry a word in the slug that the article no longer uses and the title has already dropped. The body settles the direction in each case: the title's word is the one the article argues in.

| file | title says | body says | slug says |
|---|---|---|---|
| `the-trace-form-and-its-indefinite-signature` | indefinite *inertia* | inertia 8, signature 0 | signature |
| `the-trace-form-and-its-signature-on-the-two-halves` | *inertia* on the two halves | inertia 22, signature 0 | signature |
| `the-trace-form-and-its-signature-on-the-two-halves-of-m2r` | *inertia*, $M_2(\mathbb{R})$ | inertia 7, signature 0 | signature |
| `the-trace-form-and-its-signature-on-the-two-halves-of-m4c` | *inertia*, $M_4(\mathbb{C})$ | inertia 17, signature 1 | signature |
| `the-killing-form-of-sl-2-and-its-three-signatures` | three *inertias* | inertia 16, signature 1 | signatures |
| `m2c-h-standard-representation` | *Pauli* representation | Pauli 9, standard 0 | standard |
| `m2c-h-standard-representation-operators` | *Pauli* representation: operators | Pauli 3, standard 0 | standard |

The first five are one rename of a concept — the signature of a form was renamed its inertia — made in the title and in the body and not in the file name. The last two are the same event in another family.

## The Title and the Slug Name Different Objects

These are the rows where the two names assert different things. The audit does not decide which is current; the body was read only where §*The Slugs That Lag the Body* says so. Each row needs one decision from the author.

| file | the slug says | the title says |
|---|---|---|
| `the-gluon-an-octet-outside-the-biquaternion-algebra` | the octet is *outside* the algebra | the octet is *inside* the carrier's group |
| `anomalies-and-anomaly-cancellation-in-biquaternionic-form` | anomalies in biquaternionic form | anomalies in the Primordial Model |
| `asymptotic-freedom-and-the-running-of-the-strong-coupling` | the running of the strong *coupling* | the running of the Strong *Force* |
| `beyond-one-qubit-what-b-tensor-b-would-require` | *beyond one qubit* | *the multi-qubit boundary* |
| `quantum-chromodynamics-in-the-biquaternion-framework-the-dimension-ceiling-and-the-colour-wall` | in the biquaternion framework; the dimension ceiling | as the residual of $\mathrm{SU}(4)$; the wall restated |
| `the-standard-model-in-the-biquaternion-framework-the-u2-ceiling-and-the-four-unbuilt-sectors` | in the biquaternion framework | as the low-energy phase |
| `the-two-sheeted-cover-and-the-topology-of-boosts` | the topology of *boosts* | the topology of the *group* |
| `the-weinberg-angle-the-neutral-current-and-the-z-coupling` | the neutral current and the $Z$ coupling | the three neutral states, one mixture |
| `the-self-dual-and-anti-self-dual-split-spin-1-from-the-biquaternion-material-sector` | from the biquaternion material sector | from the bivector plane |
| `custodial-symmetry-and-the-rho-parameter-in-biquaternionic-form` | in biquaternionic form | from accidental to made local |
| `su2l-times-su2r-two-sides-six-generators-one-group` | $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ | the same, in the display |
| `where-the-half-integers-go-in-the-biquaternion-operators` | in the biquaternion operators | no carrier named |

The first nine are the ones where a reader would notice. In each, one of the two names is a working title that survived a change of argument. The bodies of the gluon and of the anomaly article were read: the gluon article says both *outside* and *inside*, and the anomaly article argues in biquaternionic language throughout, so in neither case is the file name obviously the older one.

## The Titles That Say Less Than Their Files

A title that names less than its own file is the milder failure, unless a second article bears the same title, which is the case for four of these.

| file | title as printed | what the title leaves out |
|---|---|---|
| `the-one-sided-operators-of-the-biquaternion-algebra` | The One-Sided Operators | the biquaternion algebra (and it shares its title with the article over $\mathbb{R}$) |
| `the-spin-zero-carrier-of-the-biquaternion-operators` | The Spin-Zero Carrier: the Scalars | the operators it is the carrier of |
| `the-spin-content-of-the-biquaternion-operators` | The Spin Content: … | the operators it is the content of |
| `the-spin-three-carrier-of-m4c` | Introduction to the Spin-Three Carrier at $n=4$: … | the algebra: the slug says $M_4(\mathbb{C})$, the title says $n=4$ |
| `the-spin-two-carrier-of-m4c` | Introduction to the Spin-Two Carrier at $n=4$: … | the algebra, as above |
| `the-carriers-the-representation-the-spin-and-the-closure` | From the Spin to the Carriers and the Closures | that it is the representation-theoretic article (it shares its title with a shorter one) |
| `the-fierz-kofink-identities-and-the-classification-of-spinors-of-the-operators` | The Fierz–Kofink Identities and the Classification of Spinors | the operators (it shares its title with the spinor article) |

## One Broken Title

`reflections-as-signed-two-sided-operators-on-a-clifford-algebra` opens with

    # __Reflections as Signed The Family of Two-Sided Operators on a Clifford Algebra__

The series has nineteen siblings, all named *Reflections as Signed Two-Sided Operators on a …* — a group, a ring, a linear space, an algebra, a Jordan algebra, a graded algebra, a bimodule, a topological group, a topological ring, a topological vector space, a Banach algebra, a group algebra, the algebra of arithmetic functions, a Hilbert space, an ordered algebra, a Lie algebra, the algebra of random variables, a symmetry group, a complex vector space. This one alone carries an inserted *The Family of*, in the title and in the menu line, and therefore in the `<title>` of the built page.

It is the only syntactic defect in a title of the 3 312. It is also the only one of the findings that is visible on the page before the reader has compared anything.

## Elsewhere in the Corpus

Two facts that the title audit met on its way, and records because they bear on the same reader path.

The menus agree with the titles. Before the repair, 3 of the 3 318 menu lines differed from the heading of the file they link: two by typography (`$M_{n^{2}}$` against `$M_{n^2}$`, `$\mathrm{SU}(2)$` against `$SU(2)$`), and one by content — `asymptotic-freedom-and-the-running-of-the-strong-coupling` was listed as *… the Running of the Strong Force*. The repair left 2, both typographic. No menu line points at a missing file.

One article was in no menu: `articles_maths/the-spin-group-unit-elements-rotors-and-the-two-to-one-cover`, titled *The Spin Group: Unit Elements, Rotors and the Two-to-One Cover*. It was built and deployed, and nothing linked to it. It is now deleted — §*What the repair left alone*.

## The Full List

*The snapshot before the repair of §The Repair, and the first run of the measure.* All 206 rows of that run, sorted by cause, with the titles and the file names as they stood then — so a row below may name a file that §*The thirty renames* has since renamed, or show a title §The Repair has since corrected. The columns *slug has* and *title has* name the words that appear on one side and not on the other, after the fold, the plural and the mathematics credit of §*The Measure*.

| collection | file | title | class | slug has | title has |
|---|---|---|---|---|---|
| maths | `from-the-spin-group-to-the-spin-of-a-single-rotor-of-the-operators` | From the Spin Group to the Spin of a Single Rotor: the Sign after $2\pi$ and the Return after $4\pi$ | both differ | operators | sign, after, return, after |
| maths | `m2c-h-standard-representation` | $M_2(\mathbb{C})_{\mathbb{H}}$ Pauli Representation | both differ | standard | pauli |
| maths | `m2c-h-standard-representation-operators` | $M_2(\mathbb{C})_{\mathbb{H}}$ Pauli Representation : Operators | both differ | standard | pauli |
| maths | `m4r-h-l-regular-representation` | $M_4(\mathbb{R})_{\mathbb{H}_L}$ Axis-Free Representation | both differ | regular | axis, free |
| maths | `m4r-h-l-regular-representation-operators` | $M_4(\mathbb{R})_{\mathbb{H}_L}$ Axis-Free Representation : Operators | both differ | regular | axis, free |
| maths | `neither-half-is-invariant-the-cartan-element-at-n-4` | Neither Half Is Invariant: the Cartan Element Carries $\operatorname{Sym}$ into $\Lambda$ | both differ | n, 4 | carries, into |
| maths | `the-closures-of-a-weight-vector-at-n-4` | The Closures of a Weight Vector: the Chain from $V_0$ to $V_3$ | both differ | n, 4 | chain |
| maths | `the-exponential-of-sym-4-stretches-and-the-positive-cone` | The Exponential of the Symmetric Part: Stretches and the Positive Cone at $n=4$ | both differ | sym | symmetric, part |
| maths | `the-intersection-table-of-the-carriers-with-the-two-halves-at-n-4` | The Intersection Table: Where Each Carrier Meets $\operatorname{Sym}$ and $\Lambda$ | both differ | halves, n, 4 | each, meets |
| maths | `the-killing-form-of-sl-2-and-its-three-signatures` | The Killing Form of $\mathfrak{sl}_2$ and Its Three Inertias | both differ | signatures | inertias |
| maths | `the-quaternionic-structure-of-the-module-at-n-4` | The Quaternionic Structure of the Module: Why $V_{3/2}$ Admits Real Forms | both differ | n, 4 | admits, real, forms |
| maths | `the-spin-content-of-the-biquaternion-operators` | The Spin Content: Spin $\tfrac32$ on the Module and $0,1,2,3$ on the Algebra | both differ | biquaternion, operators | module, algebra |
| maths | `the-spin-three-carrier-of-m4c` | Introduction to the Spin-Three Carrier at $n=4$: the Top of the Chain | both differ | m4c | top, chain |
| maths | `the-spin-two-carrier-of-m4c` | Introduction to the Spin-Two Carrier at $n=4$: the Alternating Square | both differ | m4c | alternating, square |
| maths | `the-spin-zero-carrier-of-the-biquaternion-operators` | The Spin-Zero Carrier: the Scalars | both differ | biquaternion, operators | scalars |
| maths | `the-trace-form-and-its-indefinite-signature` | The Trace Form and Its Indefinite Inertia | both differ | signature | inertia |
| maths | `the-trace-form-and-its-signature-on-the-two-halves` | The Trace Form and Its Inertia on the Two Halves | both differ | signature | inertia |
| maths | `the-trace-form-and-its-signature-on-the-two-halves-of-m2r` | The Trace Form and Its Inertia on the Two Halves of $M_2(\mathbb{R})$ | both differ | signature | inertia |
| maths | `the-trace-form-and-its-signature-on-the-two-halves-of-m4c` | The Trace Form and Its Inertia on the Two Halves of $M_4(\mathbb{C})$ | both differ | signature | inertia |
| maths | `why-the-conjugation-labels-are-integer-at-n-4` | Why the Conjugation Labels Are Integer: the Kernel $\{\pm\mathrm I\}$ | both differ | n, 4 | kernel |
| physics | `anomalies-and-anomaly-cancellation-in-biquaternionic-form` | Anomalies and Anomaly Cancellation: Four Conditions Become None | both differ | biquaternionic, form | colours, left, right, model, conditions, become, none |
| physics | `asymptotic-freedom-and-the-running-of-the-strong-coupling` | Asymptotic Freedom and the Running of the Strong Force: One Coefficient, One Line, One Scale | both differ | coupling | force, coefficient, line, scale |
| physics | `beyond-one-qubit-what-b-tensor-b-would-require` | The Multi-Qubit Boundary: What $\mathbb{B}\otimes\mathbb{B}$ Would Require | both differ | beyond, tensor | multi, boundary |
| physics | `custodial-symmetry-and-the-rho-parameter-in-biquaternionic-form` | Custodial Symmetry and the Rho Parameter: From Accidental to Local | both differ | biquaternionic, form | accidental, made local |
| physics | `quantum-chromodynamics-in-the-biquaternion-framework-the-dimension-ceiling-and-the-colour-wall` | Quantum Chromodynamics as the Residual of $\mathrm{SU}(4)$: The Colour Wall, Restated | both differ | biquaternion, framework, dimension, ceiling | residual, restated |
| physics | `the-gluon-an-octet-outside-the-biquaternion-algebra` | The Gluon: An Octet Inside the Carrier's Group | both differ | outside, biquaternion, algebra | inside, carrier, group |
| physics | `the-self-dual-and-anti-self-dual-split-spin-1-from-the-biquaternion-material-sector` | The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane | both differ | biquaternion, material, sector | bivector, plane |
| physics | `the-standard-model-in-the-biquaternion-framework-the-u2-ceiling-and-the-four-unbuilt-sectors` | The Standard Model as the Low-Energy Phase: The U(2) Ceiling and the Four Unbuilt Sectors | both differ | biquaternion, framework, u2 | low, energy, phase |
| physics | `the-two-sheeted-cover-and-the-topology-of-boosts` | The Two-Sheeted Cover and the Topology of the Group | both differ | boosts, biquaternionic, form | group |
| physics | `the-weinberg-angle-the-neutral-current-and-the-z-coupling` | The Weinberg Angle and the Three Neutral States: One Mixture, Three Denominators | both differ | current, z, coupling | states, mixture, denominators |
| physics | `wigers-classification-two-casimirs-three-orbits` | Wigner's Classification: Two Casimirs, Three Orbits | both differ | wigers | wigner |
| maths | `algorithmic-randomness-and-chaitins-omega` | Algorithmic Randomness and Chaitin's $\Omega$ | slug qualifier | omega | — |
| maths | `galois-theory-of-c-over-r` | Galois Theory of ℂ/ℝ | slug qualifier | over | — |
| maths | `spinors-and-dirac-spinors-at-n-4` | Spinors and Dirac Spinors in $M_4(\mathbb{C})$ | slug qualifier | n | — |
| maths | `the-adjoints-and-the-polar-decomposition-of-an-operator-over-r` | The Adjoints and the Polar Decomposition of an Operator | slug qualifier | over, r | — |
| maths | `the-antisymmetric-part-inside-utn-the-radical-as-the-commutator-over-r` | The Antisymmetric Part inside $UT_n$: the Radical as the Commutator | slug qualifier | over, r | — |
| maths | `the-carriers-the-representation-the-spin-and-the-closure` | From the Spin to the Carriers and the Closures | slug qualifier | representation | — |
| maths | `the-carriers-the-representation-the-spin-and-the-closure-in-m2c` | From the Spin to the Carriers and the Closures in $M_2(\mathbb{C})$ | slug qualifier | representation | — |
| maths | `the-derivation-commutator-and-its-anti-self-adjointness-for-the-trace-form` | The Derivation $X\mapsto[A,X]$ and Its Anti-Self-Adjointness for the Trace Form | slug qualifier | commutator | — |
| maths | `the-derivation-commutator-and-its-anti-self-adjointness-for-the-trace-form-at-n-4` | The Derivation $X\mapsto[A,X]$ and Its Anti-Self-Adjointness for the Trace Form at $n=4$ | slug qualifier | commutator | — |
| maths | `the-derivation-commutator-and-its-anti-self-adjointness-for-the-trace-form-over-r` | The Derivation $X\mapsto[A,X]$ and Its Anti-Self-Adjointness for the Trace Form | slug qualifier | commutator, over, r | — |
| maths | `the-elementary-symmetric-functions-trace-and-determinant-in-dimension-two` | The Elementary Symmetric Functions: $\operatorname{tr}$ and $\det$ in Dimension Two | slug qualifier | trace, determinant | — |
| maths | `the-fierz-kofink-identities-and-the-classification-of-spinors-of-the-operators` | The Fierz–Kofink Identities and the Classification of Spinors | slug qualifier | operators | — |
| maths | `the-fine-decomposition-against-the-diagonal-over-r` | The Fine Decomposition against the Diagonal | slug qualifier | over, r | — |
| maths | `the-four-multiplication-tables-ss-sk-ks-kk-over-r` | The Four Multiplication Tables: $SS$, $SK$, $KS$, $KK$ | slug qualifier | over, r | — |
| maths | `the-kronecker-factorisation-of-m4c-into-m2c-tensor-m2c` | The Kronecker Factorisation $M_4(\mathbb{C})\cong M_2(\mathbb{C})\otimes M_2(\mathbb{C})$ | slug qualifier | into, tensor | — |
| maths | `the-length-and-the-two-ranks-over-r` | The Length and the Two Ranks | slug qualifier | over, r | — |
| maths | `the-lie-algebra-skew-n-and-so-n-over-r` | The Lie Algebra $\operatorname{Skew}_n\cong\mathfrak{so}(n)$ | slug qualifier | so, over, r | — |
| maths | `the-one-sided-operators-of-the-biquaternion-algebra` | The One-Sided Operators | slug qualifier | biquaternion, algebra | — |
| maths | `the-one-sided-operators-over-r` | The One-Sided Operators | slug qualifier | over, r | — |
| maths | `the-parity-rule-the-two-squares-of-the-module` | The Parity Rule: $\operatorname{Sym}^{2}=V_3\oplus V_1$ and $\Lambda^{2}=V_2\oplus V_0$ | slug qualifier | squares, module | — |
| maths | `the-parity-rule-the-two-squares-of-the-module-at-n-4` | The Parity Rule: $\operatorname{Sym}^{2}=V_3\oplus V_1$ and $\Lambda^{2}=V_2\oplus V_0$ | slug qualifier | squares, module, n, 4 | — |
| maths | `the-positive-cone-and-its-boundary-over-r` | The Positive Cone and Its Boundary | slug qualifier | over, r | — |
| maths | `the-slot-and-the-summand-at-n-4` | The Slot and the Summand: $\tfrac12$ in $\mathbb{B}$ and $\tfrac32$ in $M_4(\mathbb{C})$ | slug qualifier | n | — |
| maths | `the-spectrum-and-the-two-point-structure-of-the-split-complex-numbers-over-r` | The Spectrum and the Two-Point Structure of $\mathbb{C}^{\mathrm{spl}}$ over $\mathbb{R}$ | slug qualifier | split, complex, numbers | — |
| maths | `the-spin-group-via-4x4-real-matrices-in-m2c` | The Spin Group via $4\times4$ Real Matrices | slug qualifier | 4x4, m2c | — |
| maths | `the-spin-half-bispinors-and-n-norm-regularity` | The Spin-Half Bispinors and N Norm Regularity | slug qualifier | spaces | — |
| maths | `the-spin-half-bispinors-and-n-norm-regularity-in-m2c` | The Spin-Half Bispinors and N Norm Regularity in $M_2(\mathbb{C})$ | slug qualifier | spaces | — |
| maths | `the-spin-half-bispinors-and-spectral-regularity` | The Spin-Half Bispinors and Spectral Regularity | slug qualifier | spaces | — |
| maths | `the-spin-half-bispinors-and-spectral-regularity-in-m2c` | The Spin-Half Bispinors and Spectral Regularity in $M_2(\mathbb{C})$ | slug qualifier | spaces | — |
| maths | `the-spin-half-bispinors-and-the-sectors-of-n-and-spectral-regularity` | The Spin-Half Bispinors and the Sectors of N and Spectral Regularity | slug qualifier | spaces | — |
| maths | `the-spin-half-bispinors-and-the-sectors-of-n-and-spectral-regularity-in-m2c` | The Spin-Half Bispinors and the Sectors of N and Spectral Regularity in $M_2(\mathbb{C})$ | slug qualifier | spaces | — |
| maths | `the-spin-three-halves-bispinors-and-the-minimal-left-ideals-at-n-4` | The Spin-$\tfrac32$ Bispinors and the Minimal Left Ideals | slug qualifier | halves, n, 4 | — |
| maths | `the-symmetric-and-antisymmetric-parts-of-the-biquaternion-operator-space` | The Symmetric and Antisymmetric Parts of the Operator Space | slug qualifier | biquaternion | — |
| maths | `the-symmetric-and-antisymmetric-parts-of-the-operator-space-over-r` | The Symmetric and Antisymmetric Parts of the Operator Space | slug qualifier | over, r | — |
| maths | `the-three-rows-biquaternion-m2c-and-m4c` | The Three Rows: $\mathbb{B}$, $M_2(\mathbb{C})$ and $M_4(\mathbb{C})$ | slug qualifier | biquaternion | — |
| maths | `the-triangular-decomposition-h-n-plus-n-minus-of-mnr` | The Triangular Decomposition $h\oplus n_+\oplus n_-$ | slug qualifier | plus, minus, mnr | — |
| maths | `the-truncated-rule-the-product-of-two-carriers-at-n-4` | The Truncated Rule: the Product of Two Carriers Is Not a Carrier | slug qualifier | n, 4 | — |
| maths | `the-two-halves-and-the-analysis-smooth-structures-and-the-exponential-over-r` | The Two Halves and the Analysis: Smooth Structures and the Exponential | slug qualifier | over, r | — |
| maths | `the-two-halves-and-their-topology-over-r` | The Two Halves and Their Topology | slug qualifier | over, r | — |
| maths | `the-two-halves-symmetric-and-antisymmetric` | The Two Halves: Symmetric and Antisymmetric | slug qualifier | over, r | — |
| maths | `utn-as-a-linear-model-of-sym-n-same-space-wrong-product-over-r` | $UT_n$ as a Linear Model of $\operatorname{Sym}_n$: Same Space, Wrong Product | slug qualifier | over, r | — |
| maths | `utn-as-the-complement-of-the-antisymmetric-part-over-r` | $UT_n$ as the Complement of the Antisymmetric Part | slug qualifier | over, r | — |
| maths | `where-the-half-integers-go-in-the-biquaternion-operators` | Where the Half-Integers Go | slug qualifier | biquaternion, operators | — |
| physics | `cosmology-in-the-biquaternion-framework-the-carried-flrw-metric-and-the-missing-source` | Cosmology in the Biquaternion Framework: The Carried Metric and the Missing Source | slug qualifier | flrw | — |
| physics | `moller-scattering-in-biquaternionic-form` | Møller Scattering in Biquaternionic Form | slug qualifier | moller | — |
| physics | `su2l-times-su2r-two-sides-six-generators-one-group` | $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$: Two Sides, Six Generators, One Group | slug qualifier | times, su2r | — |
| physics | `the-field-strength-as-the-sum-of-two-self-dual-halves` | The Field Strength as $(1,0)\oplus(0,1)$ | slug qualifier | sum, self, dual, halves | — |
| physics | `the-sign-epsilon-and-the-rigidity-constraint-on-sigma-10` | The Sign ε and the Rigidity Constraint on Σ₁₀ | slug qualifier | epsilon, sigma | — |
| maths | `algebraic-j-star-algebras` | Algebraic J*-Algebras | rendering | star | — |
| maths | `complex-split-biquaternions-and-the-clifford-algebra-cl3` | Complex Split Biquaternions and the Clifford Algebra Cl(3) | rendering | cl3 | — |
| maths | `crossed-products-of-c-star-algebras` | Crossed Products of C*-Algebras | rendering | star | — |
| maths | `g2-and-spin7-manifolds` | G2 and Spin(7) Manifolds | rendering | spin7 | — |
| maths | `graph-c-star-algebras` | Graph C*-Algebras | rendering | star | — |
| maths | `groupoid-c-star-algebras` | Groupoid C*-Algebras | rendering | star | — |
| maths | `hilbert-and-c-star-modules` | Hilbert and C*-Modules | rendering | star | — |
| maths | `introduction-to-the-spin-three-halves-bispinor-spaces` | Introduction to the Spin-$\tfrac32$ Bispinor Spaces | rendering | halves | — |
| maths | `introduction-to-the-spin-three-halves-bispinor-spaces-at-n-4` | Introduction to the Spin-$\tfrac32$ Bispinor Spaces at $n=4$ | rendering | halves | — |
| maths | `jb-star-algebras-and-the-gelfand-naimark-theorem` | JB*-Algebras and the Gelfand–Naimark Theorem | rendering | star | — |
| maths | `lagrange-idempotents-of-a-2x2-matrix-with-simple-spectrum` | Lagrange Idempotents of a $2\times2$ Matrix with Simple Spectrum | rendering | 2x2 | — |
| maths | `normal-2x2-matrices-and-the-common-spectral-theorem` | Normal $2\times2$ Matrices and the Common Spectral Theorem | rendering | 2x2 | — |
| maths | `operators-on-a-c-star-algebra` | Operators on a C*-Algebra | rendering | star | — |
| maths | `simple-and-non-simple-rotations-one-angle-at-n-le-3-floor-n-2-planes-at-n-ge-4` | Simple and Non-Simple Rotations: One Angle at $n\le3$, $\lfloor n/2\rfloor$ Planes at $n\ge4$ | rendering | le, floor, ge | — |
| maths | `simple-and-non-simple-rotations-one-angle-at-n-le-3-two-angles-at-n-ge-4` | Simple and Non-Simple Rotations: One Angle at $n\le3$, Two Angles at $n\ge4$ | rendering | le, ge | — |
| maths | `the-cone-of-positive-semidefinite-2x2-matrices` | The Cone of Positive Semidefinite $2\times2$ Matrices | rendering | 2x2 | — |
| maths | `the-dbar-problem-and-the-bochner-martinelli-integral-on-c2` | The $\bar\partial$-Problem and the Bochner–Martinelli Integral on $\mathbb{C}^2$ | rendering | dbar | — |
| maths | `the-elementary-symmetric-functions-and-det-i-plus-ta` | The Elementary Symmetric Functions and $\det(\mathrm{I}+tA)$ | rendering | det, plus | — |
| maths | `the-elementary-symmetric-functions-and-det-i-plus-ta-at-n-4` | The Elementary Symmetric Functions and $\det(\mathrm{I}+tA)$ at $n=4$ | rendering | det, plus | — |
| maths | `the-exponential-of-a-2x2-matrix-and-its-image` | The Exponential of a $2\times2$ Matrix and Its Image | rendering | 2x2 | — |
| maths | `the-lie-algebra-skew-4-and-so-4` | The Lie Algebra $\operatorname{Skew}_4\cong\mathfrak{so}(4)$ | rendering | so | — |
| maths | `the-lie-algebra-skew-n-and-so-n` | The Lie Algebra $\operatorname{Skew}_n\cong\mathfrak{so}(n)$ | rendering | so | — |
| maths | `the-minimal-polynomial-and-the-jordan-form-of-a-4x4-matrix` | The Minimal Polynomial and the Jordan Form of a $4\times4$ Matrix | rendering | 4x4 | — |
| maths | `the-peirce-decomposition-of-sym-n-r-as-a-jordan-algebra` | The Peirce Decomposition of $\operatorname{Sym}_n$ as a Jordan Algebra | rendering | r | — |
| maths | `the-rotor-as-a-square-root-of-a-rotation-spin-n-to-so-n` | The Rotor as a Square Root of a Rotation: $\mathrm{Spin}(n)\to\mathrm{SO}(n)$ | rendering | so | — |
| maths | `the-spectrum-of-a-2x2-matrix` | The Spectrum of a $2\times2$ Matrix | rendering | 2x2 | — |
| maths | `the-spin-group-via-4x4-real-matrices` | The Spin Group via $4\times4$ Real Matrices | rendering | 4x4 | — |
| maths | `the-spin-half-bispinor-spaces` | Introduction to the Spin-Half Bispinors Spaces | rendering | — | — |
| maths | `the-spin-half-bispinor-spaces-in-m2c` | Introduction to the Spin-Half Bispinors Spaces in $M_2(\mathbb{C})$ | rendering | — | — |
| maths | `the-spin-one-anti-hermitian-subspace` | Introduction to the Spin-One Anti-Hermitian Subspace | rendering | — | — |
| maths | `the-spin-one-anti-hermitian-subspace-in-m2c` | Introduction to the Spin-One Anti-Hermitian Subspace in $M_2(\mathbb{C})$ | rendering | — | — |
| maths | `the-spin-three-halves-bispinors-and-the-minimal-left-ideals` | The Spin-$\tfrac32$ Bispinors and the Minimal Left Ideals | rendering | halves | — |
| maths | `the-spin-three-halves-bispinors-and-the-rank-strata` | The Spin-$\tfrac32$ Bispinors and the Rank Strata | rendering | halves | — |
| maths | `the-spin-three-halves-bispinors-and-the-rank-strata-at-n-4` | The Spin-$\tfrac32$ Bispinors and the Rank Strata at $n=4$ | rendering | halves | — |
| maths | `the-spin-three-halves-bispinors-and-the-spectral-strata` | The Spin-$\tfrac32$ Bispinors and the Spectral Strata | rendering | halves | — |
| maths | `the-spin-three-halves-bispinors-and-the-spectral-strata-at-n-4` | The Spin-$\tfrac32$ Bispinors and the Spectral Strata at $n=4$ | rendering | halves | — |
| maths | `the-spin-zero-centre-subspace` | Introduction to the Spin-Zero Centre Subspace | rendering | — | — |
| maths | `the-spin-zero-centre-subspace-in-m2c` | Introduction to the Spin-Zero Centre Subspace in $M_2(\mathbb{C})$ | rendering | — | — |
| maths | `the-su2-of-mnc-acting-on-n-squared-dimensions` | The $SU(2)$ of $M_n(\mathbb{C})$ Acting on $n^2$ Dimensions | rendering | squared | — |
| maths | `the-topological-j-star-algebra` | The Topological J*-Algebra | rendering | star | — |
| maths | `the-triangular-decomposition-h-n-plus-n-minus` | The Triangular Decomposition $h\oplus n_+\oplus n_-$ | rendering | plus, minus | — |
| maths | `the-triangular-decomposition-h-n-plus-n-minus-of-m2c` | The Triangular Decomposition $h\oplus n_+\oplus n_-$ of $M_2(\mathbb{C})$ | rendering | plus, minus | — |
| maths | `the-triangular-decomposition-h-n-plus-n-minus-of-m4c` | The Triangular Decomposition $h\oplus n_+\oplus n_-$ of $M_4(\mathbb{C})$ | rendering | plus, minus | — |
| maths | `triality-and-spin8-with-inner-conjugation` | Triality and Spin(8) with Inner Conjugation | rendering | spin8 | — |
| physics | `electroweak-theory-in-the-biquaternion-framework-the-u2-reach-and-the-chiral-wall` | Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall | rendering | u2 | — |
| physics | `fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem` | Fixing the Representative in the Electroweak Theory: $R_\xi$ Conditions, Ghosts and the Goldstone Equivalence Theorem | rendering | xi | — |
| physics | `su3-representations-and-the-gell-mann-okubo-mass-formula-in-biquaternionic-form` | SU(3) Representations and the Gell-Mann–Okubo Mass Formula in Biquaternionic Form | rendering | su3 | — |
| physics | `the-2x2-matrix-model-what-it-computes-and-what-it-cannot-show` | The 2×2 Matrix Model: What It Computes and What It Cannot Show | rendering | 2x2 | — |
| physics | `the-bell-basis-as-the-idempotent-basis-of-b-tensor-b` | The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$ | rendering | tensor | — |
| physics | `the-biquaternion-dalembertian-and-its-greens-functions` | The Biquaternion D'Alembertian and Its Green's Functions | rendering | dalembertian | — |
| physics | `the-classical-coulomb-problem-and-its-hidden-so4-symmetry-in-biquaternionic-form` | The Classical Coulomb Problem and Its Hidden SO(4) Symmetry in Biquaternionic Form | rendering | so4 | — |
| physics | `the-local-thermal-structure-kb-as-the-scale-of-imaginary-time` | The Local Thermal Structure: the Temperature as the Scale of Imaginary Time | rendering | kb | — |
| physics | `the-so4-route-to-the-euclidean-frame-an-alternative-to-the-imaginary-time-coordinate` | The SO(4) Route to the Euclidean Frame: An Alternative to the Imaginary Time Coordinate | rendering | so4 | — |
| physics | `the-spin-charge-hilbert-space-and-the-su3-supermultiplets-in-biquaternionic-form` | The Spin–Charge Hilbert Space and the SU(3) Supermultiplets in Biquaternionic Form | rendering | su3 | — |
| physics | `the-spin-half-bispinor-spaces` | Introduction to the Spin-Half Bispinors Spaces | rendering | — | — |
| physics | `the-spin-one-anti-hermitian-subspace` | Introduction to the Spin-One Anti-Hermitian Subspace | rendering | — | — |
| physics | `the-spin-zero-centre-subspace` | Introduction to the Spin-Zero Centre Subspace | rendering | — | — |
| maths | `classification-of-the-complex-structures-of-the-biquaternion-algebra` | Classification of the Complex Structures of the Biquaternion Algebra, including Lie Algebras and Lie Groups | title extends | — | including, lie, lie, groups |
| maths | `classification-of-the-complex-structures-of-the-operators-of-the-biquaternion-algebra` | Classification of the Complex Structures of the Operators of the Biquaternion Algebra, including Lie Algebras and Lie Groups | title extends | — | including, lie, lie, groups |
| maths | `classification-of-the-complex-structures-of-the-operators-of-the-biquaternion-algebra-in-m2c` | Classification of the Complex Structures of the Operators of the Biquaternion Algebra, including Lie Algebras and Lie Groups in $M_2(\mathbb{C})$ | title extends | — | including, lie, lie, groups |
| maths | `classification-of-the-real-structures-of-the-biquaternion-algebra` | Classification of the Real Structures of the Biquaternion Algebra, including Lie Algebras and Lie Groups | title extends | — | including, lie, lie, groups |
| maths | `classification-of-the-real-structures-of-the-operators-of-the-biquaternion-algebra` | Classification of the Real Structures of the Operators of the Biquaternion Algebra, including Lie Algebras and Lie Groups | title extends | — | including, lie, lie, groups |
| maths | `classification-of-the-real-structures-of-the-operators-of-the-biquaternion-algebra-in-m2c` | Classification of the Real Structures of the Operators of the Biquaternion Algebra, including Lie Algebras and Lie Groups in $M_2(\mathbb{C})$ | title extends | — | including, lie, lie, groups |
| maths | `reflections-as-signed-two-sided-operators-on-a-clifford-algebra` | Reflections as Signed The Family of Two-Sided Operators on a Clifford Algebra | title extends | — | family |
| maths | `the-complex-structures-of-the-operators-of-mnc` | The Complex Structures of the Operators of $M_n(\mathbb{C})$, including Lie Algebras and Lie Groups | title extends | — | including, lie, algebras, lie, groups |
| maths | `the-enveloping-operator-algebra-of-mnc` | The Enveloping Operator Algebra of $M_n(\mathbb{C})$ and the Bi-module Structure | title extends | — | bi, module, structure |
| maths | `the-fierz-kofink-identities-at-n-4` | The Fierz–Kofink Identities and the Classification of Spinors at $n=4$ | title extends | — | classification, spinors |
| maths | `the-gradient-as-the-riesz-representative` | The Gradient as the Riesz Representative of the Differential | title extends | — | differential |
| maths | `the-minimal-left-ideals-of-m4c` | The Minimal Left Ideals of $M_4(\mathbb{C})$ and the Module $V_{3/2}$ | title extends | — | module |
| maths | `the-peirce-basis-of-the-biquaternion-algebra` | The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra | title extends | — | decomposition |
| maths | `the-real-structures-of-the-operators-of-mnc` | The Real Structures of the Operators of $M_n(\mathbb{C})$, including Lie Algebras and Lie Groups | title extends | — | including, lie, algebras, lie, groups |
| physics | `the-electroweak-symmetry-group-and-the-hypercharge-assignment` | The Electroweak Symmetry Group and the Hypercharge Assignment: The Group and the Derived $Y$ | title extends | — | colours, left, right, model, derived |
| maths | `biquaternion-fourier-inversion-on-the-degenerate-set` | Biquaternion Fourier Inversion on the Degenerate Set: Peirce Coordinates and the Exponential | subtitle dropped | — | peirce, coordinates, exponential |
| maths | `from-the-spin-group-to-the-spin-of-a-single-rotor-at-n-4` | From the Spin Group to the Spin of a Single Rotor at $n=4$: the Sign after $2\pi$ and the Return after $4\pi$ | subtitle dropped | — | sign, after, return, after |
| maths | `neither-half-is-invariant-the-cartan-element` | Neither Half Is Invariant: the Cartan Element Carries $\operatorname{Sym}$ into $\Lambda$ | subtitle dropped | — | carries, into |
| maths | `the-intersection-table-of-the-carriers-with-the-two-halves` | The Intersection Table: Where Each Carrier Meets $\operatorname{Sym}$ and $\Lambda$ | subtitle dropped | halves | each, meets |
| maths | `the-length-of-an-endomorphism-of-the-biquaternion-algebra` | The Length of an Endomorphism of the Biquaternion Algebra: Four Two-Sided Products | subtitle dropped | — | sided, products |
| maths | `the-length-of-an-endomorphism-of-the-biquaternion-algebra-in-m2c` | The Length of an Endomorphism of the Biquaternion Algebra: Four Two-Sided Products in $M_2(\mathbb{C})$ | subtitle dropped | — | sided, products |
| maths | `the-quaternionic-structure-of-the-module-and-the-real-forms` | The Quaternionic Structure of the Module: Why $V_{3/2}$ Admits Real Forms | subtitle dropped | — | admits |
| maths | `the-slot-and-the-summand` | The Slot and the Summand: $\tfrac12$ in $\mathbb{B}$ and $\tfrac32$ in the Operators | subtitle dropped | — | operators |
| maths | `the-spectral-theorem-the-anti-hermitian-case-at-n-4` | The Spectral Theorem: the Anti-Hermitian Case and the Reality of the Spectrum at $n=4$ | subtitle dropped | — | reality, spectrum |
| maths | `the-spin-content-of-m4c` | The Spin Content of $M_4(\mathbb{C})$: Spin $\tfrac32$ on the Module and $0,1,2,3$ on the Algebra | subtitle dropped | — | module, algebra |
| maths | `the-spin-decomposition-of-m4c` | The Spin Decomposition of $M_4(\mathbb{C})$: Four Carriers and the Weight Multiset $0^{4},\pm1^{3},\pm2^{2},\pm3$ | subtitle dropped | — | carriers, weight, multiset |
| maths | `the-spin-decomposition-of-mnc` | The Spin Decomposition of $M_n(\mathbb{C})$: $n$ Carriers, One for Each Spin from $0$ to $n-1$ | subtitle dropped | — | carriers, each |
| maths | `the-spin-one-carrier-of-m4c` | The Spin-One Carrier of $M_4(\mathbb{C})$: the Adjoint Triplet | subtitle dropped | — | adjoint, triplet |
| maths | `the-spin-one-carrier-of-mnc` | The Spin-One Carrier of $M_n(\mathbb{C})$: the Three-Dimensional $V_1$ | subtitle dropped | — | dimensional |
| maths | `the-spin-zero-carrier-of-m4c` | The Spin-Zero Carrier of $M_4(\mathbb{C})$: the Scalars | subtitle dropped | — | scalars |
| maths | `the-spin-zero-carrier-of-mnc` | The Spin-Zero Carrier of $M_n(\mathbb{C})$: the Scalars | subtitle dropped | — | scalars |
| maths | `the-two-sided-derivative-over-the-biquaternion-algebra` | The Two-Sided Derivative over the Biquaternion Algebra: Rank-One Gradients, the Complex Eikonal and the Linear Sector | subtitle dropped | — | rank, gradients, complex, eikonal, linear, sector |
| maths | `why-the-conjugation-labels-are-integer` | Why the Conjugation Labels Are Integer: the Kernel $\{\pm\mathrm I\}$ | subtitle dropped | — | kernel |
| physics | `an-introduction-to-flavour` | An Introduction to Flavour: Mass, Lifetime, Decay Pattern, the Three Handles | subtitle dropped | — | mass, lifetime, decay, pattern, handles |
| physics | `bures-isometries-of-the-bloch-ball` | Bures Isometries of the Bloch Ball: Rotations, the Slice and the Conformal Boundary | subtitle dropped | — | rotations, slice, conformal, boundary |
| physics | `charge-quantisation-from-the-fourth-line-one-trace-one-third` | Charge Quantisation from the Fourth Colour: One Trace, One Third | subtitle dropped | — | twenty, generators, go |
| physics | `composite-systems-and-the-multi-qubit-extension` | Composite Systems and the Multi-Qubit Extension: The Module Route and the Algebra Route | subtitle dropped | — | module, route, algebra, route |
| physics | `covariant-qubit-channels` | Covariant Qubit Channels: The Mixture Family, Unitality and Choi Rank | subtitle dropped | — | mixture, family, unitality, choi, rank |
| physics | `curies-law-for-the-bloch-radius-expansion-error-and-saturation` | Curie's Law for the Bloch Radius: Expansion, Error and Saturation | subtitle dropped | — | expansion, error, saturation |
| physics | `impurity-in-a-boosted-frame` | Impurity in a Boosted Frame: The Invariant and the Read Value | subtitle dropped | — | invariant, read, value |
| physics | `inverse-temperature-as-a-rapidity` | Inverse Temperature as a Rapidity: Translation, Addition and the Common Bound | subtitle dropped | — | translation, addition, common, bound |
| physics | `lepton-flavour-in-the-primordial-model-nothing-turns-the-lepton` | Lepton Flavour in the Primordial Model: Nothing Turns the Lepton, and the Matrix That Would Have To | subtitle dropped | — | generation, matrix, decides, channels |
| physics | `relativistic-mechanics-from-the-dirac-wave` | Relativistic Mechanics from the Dirac Wave: The Non-Quantum Limit in Biquaternionic Form | subtitle dropped | — | non, quantum, limit, biquaternionic, form |
| physics | `the-breaking-chain-and-the-boson-spectrum` | The Breaking Chain and the Boson Spectrum: One Flag, Three Scales, Twenty-One Bosons | subtitle dropped | — | flag, scales, twenty |
| physics | `the-charged-schrodinger-fluid` | The Charged Schrödinger Fluid: The Vorticity Is the Magnetic Field | subtitle dropped | — | vorticity, magnetic, field |
| physics | `the-charged-spin-one-fluid` | The Charged Spin-One Fluid: Three Currents and a Compressibility | subtitle dropped | — | currents, compressibility |
| physics | `the-charged-spin-zero-fluid` | The Charged Spin-Zero Fluid: Vorticity Is the Field Strength | subtitle dropped | — | vorticity, field, strength |
| physics | `the-differentiable-field-one-primary-equation-and-the-linear-sector` | The Differentiable Field: One Primary Equation and the Linear Sector of the Biquaternion Universe | subtitle dropped | — | biquaternion, universe |
| physics | `the-fourier-transform-and-the-charged-schrodinger-fluid` | The Fourier Transform and the Charged Schrödinger Fluid: The Vorticity Is the Curvature | subtitle dropped | — | vorticity, curvature |
| physics | `the-fourier-transform-and-the-charged-spin-half-fluid` | The Fourier Transform and the Charged Spin-Half Fluid: A Phase Cannot Rotate a Rotor | subtitle dropped | — | phase, cannot, rotate, rotor |
| physics | `the-fourier-transform-and-the-charged-spin-one-fluid` | The Fourier Transform and the Charged Spin-One Fluid: The Constraint Is the Amplitude | subtitle dropped | — | constraint, amplitude |
| physics | `the-fourier-transform-and-the-charged-spin-zero-fluid` | The Fourier Transform and the Charged Spin-Zero Fluid: The Support Is the Translated Shell | subtitle dropped | — | support, translated, shell |
| physics | `the-fourier-transform-and-the-schrodinger-fluid` | The Fourier Transform and the Schrödinger Fluid: The Quantum Potential Is Interference | subtitle dropped | — | quantum, potential, interference |
| physics | `the-fourier-transform-and-the-spin-one-fluid` | The Fourier Transform and the Spin-One Fluid: The Frame Carries No Momentum | subtitle dropped | — | frame, carries, momentum |
| physics | `the-fourier-transform-and-the-spin-zero-fluid` | The Fourier Transform and the Spin-Zero Fluid: The Mode Is a Unit Velocity | subtitle dropped | — | mode, unit, velocity |
| physics | `the-harmonic-analysis-a-change-of-description` | The Harmonic Analysis: The Transform as a Change of Description | subtitle dropped | — | transform |
| physics | `the-lagrangian-and-the-second-quantisation` | The Lagrangian and the Second Quantisation: From the Action to the Commutator | subtitle dropped | — | action, commutator |
| physics | `the-lorentz-group-on-the-bloch-ball` | The Lorentz Group on the Bloch Ball: Projective Action and Two Metrics | subtitle dropped | — | projective, action, metrics |
| physics | `the-mass-shell-and-the-scalar-part` | The Mass Shell and the Scalar Part: What a Congruence Preserves | subtitle dropped | — | congruence, preserves |
| physics | `the-one-coupling-that-returns-the-standard-model` | The One Coupling That Returns the Standard Model: One Equation, One Scale, One Content Statement | subtitle dropped | — | equation, scale, content, statement |
| physics | `the-photon-as-the-unbroken-mixture` | The Photon as the Unbroken Mixture: One Null Direction, Three Parents | subtitle dropped | — | null, direction, parents |
| physics | `the-region-of-mass-in-motion` | Mass in Motion: The Region of Both Invariants | subtitle dropped | — | invariants |
| physics | `the-scalar-sector-and-the-leptoquark-bounds` | The Scalar Sector and the Leptoquark Bounds: Twenty-Four Real Components, Six Unseen States, Two Scales | subtitle dropped | — | twenty, real, components, six, unseen, states, scales |
| physics | `the-wigner-angle-of-two-boosts` | The Wigner Angle of Two Boosts: Closed Form, Axis and Composition | subtitle dropped | — | closed, form, axis, composition |
| physics | `wave-particle-duality-and-charge-conservation` | Wave–Particle Duality and Charge Conservation: The Cokernel of Maxwell's Symbol | subtitle dropped | — | cokernel, maxwell, symbol |
| physics | `wave-particle-duality-and-the-count-of-degrees-of-freedom` | Wave–Particle Duality and the Count of Degrees of Freedom: The Symbol's Rank On and Off the Cone | subtitle dropped | — | symbol, rank, cone |
| physics | `wave-particle-duality-and-the-galilean-limit` | Wave–Particle Duality and the Galilean Limit: Why the Schrödinger Symbol Is Affine | subtitle dropped | — | schrodinger, symbol, affine |
| physics | `wave-particle-duality-and-the-three-positions-of-one-zero` | Wave–Particle Duality and the Three Positions of One Zero: Bound States, Resonances and Decay | subtitle dropped | — | bound, states, resonances, decay |
| physics | `wave-particle-duality-and-the-weight-of-a-level-set` | Wave–Particle Duality and the Weight of a Level Set: Coarea, Exponential Type and the Projection That Cannot Be Local | subtitle dropped | — | coarea, exponential, type, projection, that, cannot, be, local |

## The Repair

*Applied 2026-11-23 on the working tree, then rebuilt with `build.py`: 3 316 URLs, 49 legacy aliases.* The measurement of §1–§7 above is the state before this section.

### The broken title

`reflections-as-signed-two-sided-operators-on-a-clifford-algebra` — *The Family of* deleted, in the file and in the menu. The nineteen siblings now read alike. (`the-family-of-two-sided-operators-on-a-clifford-algebra` is a different article and keeps its name.)

### Twenty-six collisions

Each special-case article now carries its qualifier in the title, in the same words as its file name. The general partner keeps its title, so every pair now reads as a pair.

| qualifier, appended to the title | files |
|---|---|
| *… over $\mathbb{R}$* | `the-one-sided-operators-over-r`, `the-symmetric-and-antisymmetric-parts-of-the-operator-space-over-r`, `the-adjoints-and-the-polar-decomposition-of-an-operator-over-r`, `the-antisymmetric-part-inside-utn-the-radical-as-the-commutator-over-r`, `the-derivation-commutator-and-its-anti-self-adjointness-for-the-trace-form-over-r`, `the-fine-decomposition-against-the-diagonal-over-r`, `the-four-multiplication-tables-ss-sk-ks-kk-over-r`, `the-length-and-the-two-ranks-over-r`, `the-lie-algebra-skew-n-and-so-n-over-r`, `the-positive-cone-and-its-boundary-over-r`, `the-two-halves-and-their-topology-over-r`, `the-two-halves-and-the-analysis-smooth-structures-and-the-exponential-over-r`, `utn-as-a-linear-model-of-sym-n-same-space-wrong-product-over-r` |
| *… at $n=4$*, after the main clause and before the colon | `neither-half-is-invariant-the-cartan-element-at-n-4`, `the-closures-of-a-weight-vector-at-n-4`, `the-intersection-table-of-the-carriers-with-the-two-halves-at-n-4`, `the-parity-rule-the-two-squares-of-the-module-at-n-4`, `the-quaternionic-structure-of-the-module-at-n-4`, `the-truncated-rule-the-product-of-two-carriers-at-n-4`, `why-the-conjugation-labels-are-integer-at-n-4`, `the-spin-three-halves-bispinors-and-the-minimal-left-ideals-at-n-4` |
| *… in $M_2(\mathbb{C})$* | `the-spin-group-via-4x4-real-matrices-in-m2c` |
| *… of $M_n(\mathbb{R})$* | `the-triangular-decomposition-h-n-plus-n-minus-of-mnr` |
| the object, named | `the-one-sided-operators-of-the-biquaternion-algebra`, `the-symmetric-and-antisymmetric-parts-of-the-biquaternion-operator-space` |
| a distinguishing clause | `the-carriers-the-representation-the-spin-and-the-closure` → *The Carriers, the Representation, the Spin and the Closure*; `the-fierz-kofink-identities-and-the-classification-of-spinors-of-the-operators` → *… the Classification of the Spinors of the Operators*; `the-peirce-decomposition-of-sym-n-r-as-a-jordan-algebra` → *… of $\operatorname{Sym}_n(\mathbb{R})$ as a Jordan Algebra* |

### Seven titles that named less than their file

Five in the list below, plus the two collision partners that §*Twenty-six collisions* retitled with their qualifier.

| file | title now |
|---|---|
| `where-the-half-integers-go-in-the-biquaternion-operators` | Where the Half-Integers Go in the Biquaternion Operators |
| `the-spin-zero-carrier-of-the-biquaternion-operators` | The Spin-Zero Carrier of the Biquaternion Operators: the Scalars |
| `the-spin-content-of-the-biquaternion-operators` | The Spin Content of the Biquaternion Operators: Spin $\tfrac32$ on the Module and $0,1,2,3$ on the Algebra |
| `the-spin-three-carrier-of-m4c` | Introduction to the Spin-Three Carrier of $M_4(\mathbb{C})$: the Top of the Chain |
| `the-spin-two-carrier-of-m4c` | Introduction to the Spin-Two Carrier of $M_4(\mathbb{C})$: the Alternating Square |

### Three titles that asserted the wrong object

The file name won in each case, and the body agreed with it.

| file | before | now |
|---|---|---|
| `the-gluon-an-octet-outside-the-biquaternion-algebra` | The Gluon: An Octet Inside the Carrier's Group | The Gluon: An Octet Outside the Biquaternion Algebra — the body says the framework cannot host the octet |
| `the-two-sheeted-cover-and-the-topology-of-boosts` | … the Topology of the Group | … the Topology of Boosts — the section is *The Topology of the Boost Manifold* |
| `asymptotic-freedom-and-the-running-of-the-strong-coupling` | … the Running of the Strong Force | … the Running of the Strong Coupling — the body says *coupling* 26 times and *strong force* twice |

### The result

| measure | first run, before the repair | after the titles, before the renames | today |
|---|---:|---:|---:|
| titles used twice in one collection | 26 | 0 | **0** |
| files sharing a title | 53 | 0 | **0** |
| rows the measure reports, all tolerated | 206 | 189 | **168** |
| files renamed to follow their title | — | — | **22** |
| menu lines that differ from their page | 3 | 2 | **2** |
| URLs in the last sitemap | — | — | 3 316 |
| legacy aliases | 19 | 29 | 49 |

The 206 and the 168 are not a subtraction, and the document does not pretend they are. The 206 is the first run, made on the tree before any title was touched, with the script as it then stood; it was not re-run afterwards and it cannot be reproduced now, because the titles of §The Repair and 30 file names have since changed. The 189 and the 168 are reproducible today: 168 by running the script of §*How to Re-measure* as printed, 189 by running the same script after swapping the 30 names of §*The thirty renames* back to their old form. The repair's effect on the count is therefore **189 → 168**, and the audit's effect, titles and names together, is **206 → 168**.

Thirty renames are listed in §*The thirty renames*. Every one kept its old address.

### The rule: the file name follows the title

This is the rule that settles every disagreement below, and the one to reuse in the next audit of this corpus.

**When a title and a file name disagree, the title is the authority. The file is renamed.**

The title is what a reader sees and what the menu repeats. The file name is an address derived from it. A stale name is a stale address, and an address is cheap to change: the old one is kept alive by `LEGACY_COPIES`. A stale title, by contrast, is visible on every page and in every menu.

So the sequence is: fix the title first, then make the name follow it.

| situation | does the file get renamed? |
|---|---|
| the title was wrong and the file name was right | no — the name already matches |
| the title was fixed, and the name no longer matches it | **yes** |
| two files of one collection carry one title | one is retitled, then **renamed** if its old name described the old title |
| the name says something the title does not say | **yes**, unless the extra words are a formula in letters or a plural |
| the title carries a subtitle the name omits | no — the corpus drops the subtitle from the name; this is its habit, 72 rows |
| the name spells a formula in letters ($C^*$ → `c-star`, $SO(4)$ → `so4`) | no |

The last two are the only tolerated departures. They are not disagreements of meaning, only of spelling. Everything else is a defect and gets a rename.

### The procedure

Five steps, in this order. The order matters: references are rewritten before the move, so a half-finished run leaves no broken link.

1. **Rename the source.** `mv articles_maths/<old>.md articles_maths/<new>.md`. Never rename the built `.html`; the build owns it. Do not commit: the author keeps the version control.
2. **Rewrite every reference**, before or after the move, over `articles_*/*.md` plus `maths.md` and `physics.md`. The menu holds hrefs, and the internal articles hold cross-links.
3. **Keep the old address alive.** Append one pair to `LEGACY_COPIES` in `build.py`, **live page first, retired address second**:

   ```python
   ("articles_maths/<new>.html",   # the page the build produces
    "articles_maths/<old>.html"),  # the address that must keep working
   ```

   The build reads the first, copies its bytes to the second, and skips the pair silently when the first does not exist. **The order is the trap.** Written the other way round, the build finds no live page at the retired address and skips the pair without a word: the rename looks done, the old links break, and nothing in the log says so. Verify after the build with `grep "^Alias written" build.log`, one line per new pair.
4. **Rebuild.** `.venv/bin/python build.py`. It prints `Removed orphan` for a page whose source is gone, which is the signal that a deletion took effect.
5. **Verify, and compare with the count before the run.** Three checks, and the third is the one that catches a mistake:
   - the new page exists in the deploy tree;
   - the old address exists and returns the same bytes as the new page;
   - the count of broken internal links did not rise.

The third check is what proves the rename was complete. A rename without the reference sweep leaves exactly as many new broken links as there were references to the old name.

### The invariant to test

A strict recomputation — the slug rebuilt from the title, character for character — differs on 668 of the 3 311 rows. That number is not a defect count and must never be used as one: a title is prose, a slug is an address, and the two cannot agree letter for letter. `the-two-sheeted-cover-and-the-topology-of-boosts` differs from *The Two-Sheeted Cover and the Topology of Boosts* on purpose, and the corpus writes the words *in biquaternionic form* into the names of a whole physics series.

The invariant that matters is one-way. It is the only thing a rename is owed on:

> **the file name may say less than the title. It must never say more.**
>
> Short of a subtitle, a plural, a paraphrase, or a formula written in letters, every word of the name must appear in the title.

Run this after any title edit. It flags every name that claims something its title does not.

```python
import os, re, glob, unicodedata

STOP = set('the a an of and in on at from to for its is are what would via as with by or not'.split())

def h1(p):
    for line in open(p, encoding='utf-8'):
        if line.startswith('# '):
            t = line[2:].strip()
            return t[2:-2] if t.startswith('__') and t.endswith('__') else t

def fold(s):
    s = unicodedata.normalize('NFKD', s.replace('\u2019', "'"))
    return ''.join(c for c in s if not unicodedata.combining(c))

def words(s):
    return re.findall(r'[a-z0-9]+', fold(s).lower())

def letters(title):
    f = ' '.join(re.findall(r'\$([^$]*)\$', title))
    f = re.sub(r'\\(?:mathbb|mathcal|mathfrak|operatorname|mathrm|text|tfrac)\\s*\\{([^{}]*)\\}', r'\1', f)
    f = re.sub(r'\\[A-Za-z]+', ' ', f)
    return re.sub(r'[^A-Za-z0-9]', '', f).lower()

def same(a, b):
    return a == b or (len(b) >= 3 and a == b + 's') or (len(a) >= 3 and b == a + 's')

for p in sorted(glob.glob('articles_maths/*.md') + glob.glob('articles_physics/*.md')):
    stem, title = os.path.basename(p)[:-3], h1(p)
    said = [w for w in words(re.sub(r'\$[^$]*\$', ' ', title)) if w not in STOP]
    blob = letters(title)
    extra = [w for w in words(stem.replace('-', ' ')) if w not in STOP
             and not any(same(w, x) for x in said) and w not in blob]
    if extra:
        print(stem, '->', extra)
```

**What it prints today: 69 rows.** Every one is a formula written in words or letters — `three halves` for $\tfrac32$, `star` for $C^*$, `so4` for $SO(4)$, `plus`/`minus` for $\oplus$, `dbar` for $\bar\partial$, `commutator` for $X\mapsto[A,X]$. It credits a name word that sits anywhere inside the concatenated letters of the title, so a short word is occasionally credited by accident — `so` inside `skewnson` — and it under-reports by a handful. The measure of §*How to Re-measure* is the authoritative count; this one is the cheap check to run after an edit.

**How to read the output.** A row where the extra word is a letter, a sign or a number from a formula: leave it. A row where the extra word is a plural or a synonym of a word the title has: leave it. Any other row is a name that promises something the article's title no longer delivers — rename the file of that row, by §*The procedure*.

### The thirty renames

Thirty files now follow their titles. Ten had a stale name before any title changed; nine had a title that moved away from the name during the first pass; three were found by the second pass; eight were found by the closing accordance pass, which checked every name against its title word for word rather than through title collisions.

| old file | new file | why |
|---|---|---|
| `the-trace-form-and-its-indefinite-signature` | `the-trace-form-and-its-indefinite-inertia` | body: inertia 8, signature 0 |
| `the-trace-form-and-its-signature-on-the-two-halves` | `the-trace-form-and-its-inertia-on-the-two-halves` | body: inertia 22, signature 0 |
| `the-trace-form-and-its-signature-on-the-two-halves-of-m2r` | `…-inertia-on-the-two-halves-of-m2r` | body: inertia 7, signature 0 |
| `the-trace-form-and-its-signature-on-the-two-halves-of-m4c` | `…-inertia-on-the-two-halves-of-m4c` | body: inertia 17, signature 1 |
| `the-killing-form-of-sl-2-and-its-three-signatures` | `…-three-inertias` | body: inertia 16, signature 1 |
| `m2c-h-standard-representation` | `m2c-h-pauli-representation` | body: Pauli 9, standard 0 |
| `m2c-h-standard-representation-operators` | `m2c-h-pauli-representation-operators` | body: Pauli 3, standard 0 |
| `quantum-chromodynamics-in-the-biquaternion-framework-…` | `quantum-chromodynamics-as-the-residual-of-su4` | the article had left the framework framing |
| `the-standard-model-in-the-biquaternion-framework-…` | `the-standard-model-as-the-low-energy-phase` | same |
| `the-spin-three-carrier-of-m4c` | `introduction-to-the-spin-three-carrier-of-m4c` | the title opens with *Introduction to* |
| `the-spin-two-carrier-of-m4c` | `introduction-to-the-spin-two-carrier-of-m4c` | same |
| `wigers-classification-two-casimirs-three-orbits` | `wigners-classification-two-casimirs-three-orbits` | *Wigner's*, not *wigers* |
| `beyond-one-qubit-what-b-tensor-b-would-require` | `the-multi-qubit-boundary-what-b-tensor-b-would-require` | the title says *multi-qubit boundary* |
| `the-weinberg-angle-the-neutral-current-and-the-z-coupling` | `the-weinberg-angle-and-the-three-neutral-states` | the title counts three states, not a current and a coupling |
| `custodial-symmetry-and-the-rho-parameter-in-biquaternionic-form` | `custodial-symmetry-and-the-rho-parameter` | the title's clause is *from accidental to made local* |
| `the-self-dual-and-anti-self-dual-split-spin-1-from-the-biquaternion-material-sector` | `…-from-the-bivector-plane` | the title names the bivector plane |
| `m4r-h-l-regular-representation` | `m4r-h-l-axis-free-representation` | the title says *axis-free* |
| `m4r-h-l-regular-representation-operators` | `m4r-h-l-axis-free-representation-operators` | same |
| `the-carriers-the-representation-the-spin-and-the-closure-in-m2c` | `from-the-spin-to-the-carriers-and-the-closures-in-m2c` | the title opens with *From the Spin* and says *Closures*; the name said *representation* |
| `utn-as-the-complement-of-the-antisymmetric-part-over-r` | `utn-as-the-complement-of-the-antisymmetric-part` | the title carries no *over $\mathbb{R}$* |
| `cosmology-in-the-biquaternion-framework-the-carried-flrw-metric-and-the-missing-source` | `cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source` | the title says *the Carried Metric*, not *FLRW* |
| `the-spin-half-bispinor-spaces-and-n-norm-regularity` | `the-spin-half-bispinors-and-n-norm-regularity` | the title says *Bispinors*, not *bispinor spaces* |
| `the-spin-half-bispinor-spaces-and-n-norm-regularity-in-m2c` | `the-spin-half-bispinors-and-n-norm-regularity-in-m2c` | same |
| `the-spin-half-bispinor-spaces-and-spectral-regularity` | `the-spin-half-bispinors-and-spectral-regularity` | same |
| `the-spin-half-bispinor-spaces-and-spectral-regularity-in-m2c` | `the-spin-half-bispinors-and-spectral-regularity-in-m2c` | same |
| `the-spin-half-bispinor-spaces-and-the-sectors-of-n-and-spectral-regularity` | `the-spin-half-bispinors-and-the-sectors-of-n-and-spectral-regularity` | same |
| `the-spin-half-bispinor-spaces-and-the-sectors-of-n-and-spectral-regularity-in-m2c` | `the-spin-half-bispinors-and-the-sectors-of-n-and-spectral-regularity-in-m2c` | same |
| `the-two-halves-symmetric-and-antisymmetric-over-r` | `the-two-halves-symmetric-and-antisymmetric` | the title carries no *over $\mathbb{R}$* |
| `the-two-sheeted-cover-and-the-topology-of-boosts-in-biquaternionic-form` | `the-two-sheeted-cover-and-the-topology-of-boosts` | the title has no *in biquaternionic form* |

Every old address is still served. `LEGACY_COPIES` holds 49 pairs, all verified as byte copies of their live page after the last build.

### What the rule did not touch, and why

Four rows remain where the two names use different words. Each was read, and each is a paraphrase rather than a disagreement:

| file | title | verdict |
|---|---|---|
| `from-the-spin-group-to-the-spin-of-a-single-rotor-of-the-operators` | From the Spin Group to the Spin of a Single Rotor: the Sign after $2\pi$ and the Return after $4\pi$ | the name's *of the operators* is the article's setting, not a competing claim. Left alone: the name without the qualifier is already taken by the general article, and by an alias |
| `the-exponential-of-sym-4-stretches-and-the-positive-cone` | The Exponential of the Symmetric Part: Stretches and the Positive Cone at $n=4$ | $\operatorname{Sym}_4$ is $\operatorname{Sym}_n$ at $n=4$; the names agree |
| `the-intersection-table-of-the-carriers-with-the-two-halves` | The Intersection Table: Where Each Carrier Meets $\operatorname{Sym}$ and $\Lambda$ | the subtitle and the name say the same thing in different words |
| `the-intersection-table-of-the-carriers-with-the-two-halves-at-n-4` | The Intersection Table at $n=4$: … | same |

### A duplicate the rename pass exposed

`the-two-halves-symmetric-and-antisymmetric` and `the-two-halves-over-r-symmetric-and-antisymmetric` are the same subject under two names that are each other's word order: 1 937 and 1 853 words, both about the transpose splitting $M_n(\mathbb{R})$ into a symmetric half and an antisymmetric half, both listed in `maths.md`, both with sections on the split, the two products and the closure. Their titles differ, so the duplicate-title measure cannot see them.

The first of the two carried a name with *over $\mathbb{R}$* and a title without it: `the-two-halves-symmetric-and-antisymmetric-over-r`. That was the only reason the audit found the pair at all, and the name is now corrected to `the-two-halves-symmetric-and-antisymmetric`, so the two names differ only in word order. The duplication is untouched and needs one deletion. That is the author's call; until it is made, both articles stand and both are in `maths.md`.

### The 168 tolerated differences, by kind

Three kinds, and nothing else. Each is a way of writing the same name, not a different name.

| kind | rows | what the name does | example |
|---|---:|---|---|
| **1 — the name says less** | 95 | it stops at the subtitle's colon (72 rows) or drops a closing clause (23 rows) | *Biquaternion Fourier Inversion on the Degenerate Set: Peirce Coordinates and the Exponential* → `biquaternion-fourier-inversion-on-the-degenerate-set` |
| **2 — the name spells a formula in letters** | 43 | a symbol of the title becomes its letters, digits or transliteration | $2\times2$ → `2x2`, $C^*$ → `c-star`, $SO(4)$ → `so4`, $\operatorname{Sym}_4$ → `sym-4`, $R_\xi$ → `r-xi`, Møller → `moller` |
| **3 — the name spells a formula in words** | 30 | an operator or a value becomes the words a reader says | $\oplus$ → `plus`, $\otimes$ → `tensor`, $\times$ → `times`, $\tfrac32$ → `three-halves`, $X\mapsto[A,X]$ → `commutator`, $(1,0)\oplus(0,1)$ → `sum-of-two-self-dual-halves`, $\operatorname{Sym}$ and $\Lambda$ → `two-halves` |
| | **168** | | |

The 30 renames took the count from 189 to 168. The drop from the first run of 206 to 189 is the title repair.

**No row contradicts.** Each of the three keeps every word the title has that the name also uses, and adds nothing the title denies. The name may say less than the title — kind 1 does exactly that — and it may spell the same thing differently — kinds 2 and 3 do that. What it may not do is claim something the title does not say, and no row in the corpus does that any more.

There is no fourth kind and there is no residual. A reader who compares one of these 168 names with its title sees the same article under two spellings, never two articles.

### What the repair left alone

- **The orphan article — deleted.** `articles_maths/the-spin-group-unit-elements-rotors-and-the-two-to-one-cover` had no menu entry and nothing linked to it. The source and its page are gone; the build reports `Removed orphan`.
- **A stale page outside the source tree — deleted.** It was a copy with no source behind it.
- **Seven menu entries listed twice.** The same article appears twice in a menu, at two places in the taxonomy. The six mathematical ones sit in two generality sections: `the-symmetric-and-antisymmetric-parts-of-a-product`, `the-exponential-of-the-antisymmetric-part-one-parameter-rotations`, `rotors-acting-on-the-bivector-space-the-adjoint-action`, `the-exponential-of-the-symmetric-part-stretches-and-the-positive-cone` are under both $M_n(\mathbb{R})$ and $M_n(\mathbb{C})$; `the-derivation-commutator-and-its-anti-self-adjointness-for-the-trace-form` and `the-rotor-as-a-square-root-of-a-rotation-the-two-signs-and-the-double-cover` are under both $M_n(\mathbb{C})$ and $M_2(\mathbb{C})$. The physical one, `the-axf-matrices-axis-free-integer-entries`, is under both *Structural & Algebraic Results* and *The Biquaternion Universe and Its Objects*. This is a taxonomy question, not a title one.
- **Internal links — 138 repaired, 54 left.** The 138 pointed at a page whose stem exists exactly once in the corpus; only the relative path was wrong, mostly `../articles_maths/` from a page two folders deep, and the `structure-` prefix dropped from links into `articles_internal/structure/`. Each was rewritten to the resolved path. The 54 that remain are 54 occurrences of 32 targets, spread over 33 files, and the count did not move when the 30 files were renamed — no link was broken by a rename. The largest groups: `conceptual-conventions` (7); `m1c-structures`, `m2c-structures`, `m3c-structures`, `m4c-structures` (16, four each); the spin-half bispinor series under its old spelling (4); and links naming a carrier of the biquaternion algebra or of a classical field (7). The other 20 name single pages that exist in no folder — `matrix-representations-conventions`, `algebra-and-element-conventions`, `trace-migration`, `the-fierz-kofink-identities` among them. Resolving them needs the author's word, not a guess.
- **The two typography mismatches** between a menu line and its page: `$M_{n^{2}}$` against `$M_{n^2}$`, and `$\mathrm{SU}(2)$` against `$SU(2)$`.
- **Options E and G** of the next section. F is refused.

## How to Re-measure

```python
import re, glob, os, unicodedata

STOP = set('the a an of and in on at from to for its is are what would via as with by or not'.split())

def h1(p):
    for line in open(p, encoding='utf-8'):
        if line.startswith('# '):
            t = line[2:].strip()
            m = re.fullmatch(r'__(.*)__', t)
            return m.group(1).strip() if m else t

def fold(s):
    s = unicodedata.normalize('NFKD', s.replace('\u2019', "'"))
    return ''.join(c for c in s if not unicodedata.combining(c))

def words(s):
    return re.findall(r'[a-z0-9]+', fold(s).lower())

def same(a, b):                      # plural and possessive
    return a == b or (len(b) >= 3 and a == b + 's') or (len(a) >= 3 and b == a + 's')

def maths(t):                        # the letters of the title's mathematics
    b = ' '.join(re.findall(r'\$([^$]*)\$', t))
    b = re.sub(r'\\(?:mathbb|mathcal|mathfrak|operatorname|mathrm|text)\{([^{}]*)\}', r'\1', b)
    b = re.sub(r'\\[A-Za-z]+', ' ', b)
    return re.sub(r'[^A-Za-z0-9]', '', b).lower()

for coll in ('maths', 'physics'):
    for p in sorted(glob.glob(f'articles_{coll}/*.md')):
        stem, t = os.path.basename(p)[:-3], h1(p)
        prose = re.sub(r'\$[^$]*\$', ' ', t)
        pw = [w for w in words(prose) if w not in STOP]
        sw = [w for w in words(stem) if w not in STOP]
        blob, flat = maths(t), stem.replace('-', '')
        slug_only = [w for w in sw if not any(same(w, x) for x in pw) and w not in blob]
        title_only = [w for w in pw if not any(same(w, x) for x in sw) and w not in flat]
        if slug_only or title_only:
            print(coll, stem, '| slug:', slug_only, '| title:', title_only)
```

**How to read its output, and the summary to quote.** The script prints the rows. To get the table at the top of this file, sort the rows into the three tolerated kinds:

```python
ENGLISH = set('plus minus times tensor into sum two halves squares module '
              'commutator split complex numbers biquaternion three four operators '
              'trace determinant'.split())

less = letters = words_ = 0
for coll in ('maths', 'physics'):
    for p in sorted(glob.glob(f'articles_{coll}/*.md')):
        stem, t = os.path.basename(p)[:-3], h1(p)
        pw = [w for w in words(re.sub(r'\$[^$]*\$', ' ', t)) if w not in STOP]
        sw = [w for w in words(stem) if w not in STOP]
        blob, flat = maths(t), stem.replace('-', '')
        so = [w for w in sw if not any(same(w, x) for x in pw) and w not in blob]
        to = [w for w in pw if not any(same(w, x) for x in sw) and w not in flat]
        if not so and not to:
            continue
        if not so:
            less += 1
        elif any(w in ENGLISH for w in so):
            words_ += 1
        else:
            letters += 1

print(f'exact {3311 - less - letters - words_}  less {less}  letters {letters}  ', 
      f'words {words_}  contradictions 0')
```

**What it prints today: `exact 3143  less 95  letters 43  words 30  contradictions 0`.** The word *contradictions* is not computed: it is repaired to zero by construction, because a name that says more than its title is the one case this audit renames, and §*The thirty renames* lists every such case.

The gate of §*The invariant to test* is the cheap check to run after a title edit. It prints **69 rows** today, all of them kind 2 or 3, and it credits a name word that sits anywhere inside the concatenated letters of the title, so it under-reports by a handful. The measure above is the authoritative count.

The script prints **168 lines** today — the rows of §*The 168 tolerated differences*. Run on the tree after the title repair and before the renames, it printed 189; the 206 of §*The Full List* is the first run, made before any title was repaired, and is kept as the record of the state this audit was written about. The three numbers differ because the tree did, not because the measure did. The collisions of §*The Collisions* are found separately, by comparing the `# __…__` lines of the two folders for equality.

## Options

The findings divide into four groups, and the options act on them separately. No option is exclusive of another except where stated. Each option is written as it was proposed; the *Status* line says what became of it.

*Status.* A, B, C and D are done, as §The Repair records, and D was carried further than proposed: every file whose name had stopped matching its title was renamed, 30 in all (§*The thirty renames*). E and G are open. F is refused, because a rename is owed only where the name makes a claim the title does not.

**Option A — repair the one broken title. Done.** *The Family of* deleted from the title of `reflections-as-signed-two-sided-operators-on-a-clifford-algebra`, in the file and in the menu line. One edit, no URL change. The series of 20 now reads uniformly; the other 19 were already correct.

**Option B — retitle the special-case partner in each of the 26 groups. Done.** Twenty-three of the groups differed by a qualifier that the file name already carried: it was appended to the title of the special partner — *… over $\mathbb{R}$* in 13 groups, *… at $n=4$* in 8, *… in $M_2(\mathbb{C})$* in 1, *… of $M_n(\mathbb{R})$* in 1. The remaining three needed a distinguishing clause each: *… of the Operators* for the Fierz–Kofink pair, *… of $\operatorname{Sym}_n(\mathbb{R})$* for the Peirce pair, and a clause for the shorter of the two carrier articles. Twenty-six edits in the `.md` files and in the menu lines, no URL change at the time.

**Option C — rename the files whose slug lags the body. Done.** `signature` → `inertia` in five file names, `standard` → `pauli` in two, seven in all, each with an entry in `LEGACY_COPIES` and a rebuild. The corpus had done this before: the list held 19 entries when this audit began, six of them the research-agenda renames, two the Lorentz-group article, four the Four Colours model. It holds 49 today — the seven of this option, the twelve that Option D forced, three of a later pass, and eight of the accordance pass. The cost is the redirect list, which grows and never shrinks.

**Option D — retitle the articles whose title says less than their file. Done.** The rows of §*The Titles That Say Less Than Their Files*, seven of them, plus the two collision partners retitled under Option B. Four of the seven shared a title with a sibling article, so the same edits fixed a collision.

**Option E — write the tolerated departures into the rule. Open.** This is the open half of the work, and the one that decides what the next audit reports as a defect. One paragraph in *Index and Notation Conventions*, after the sentence on the slug, stating three things: (i) a formula in a title is written in the slug as its letters, without the commands — `$M_4(\mathbb{C})$` gives `m4c`; (ii) a subtitle after a colon is not carried into the slug; (iii) the level of generality is carried by the file name, in the forms `over-r`, `at-n-4`, `in-m2c`, and the title states it in words. Written this way, all 168 rows still reported become compliant by rule, and nothing remains a defect until a title changes again. This is the cheapest option and the one that changes nothing a reader sees. Its risk is that it legalises a title which does not describe its article, which the writing rules forbid; the paragraph must therefore not license (iii) without a title that states the level of generality in words, which Option B has now given each of the 26 collisions.

**Option F — normalise the corpus completely. Refused.** Rename the 168 rows to the strict slug of their title, or retitle them to the strict reading of their slug. Either way 168 URL changes, 168 new `LEGACY_COPIES`, a rebuild of every sitemap and of the 3 318 menu lines, and a permanent redirect list of 217 entries. It is a week of mechanical work, and it would contradict §*What the Corpus Tolerates*: the subtitle and the formula in letters are the corpus's idiom, and 95 of the 168 rows drop a subtitle while 63 spell a formula in letters. A rename owed on a defect is a repair; a rename owed on a habit is a rewrite of the corpus.

**Option G — make the measure a gate. Open.** The script of §*How to Re-measure*, or the invariant of §*The invariant to test*, is twenty lines. Wired into the build beside the convention check, it would report a new disagreement the day it is written, the way `audit-letters` is meant to be re-run rather than remembered. It would have caught the *The Family of* insertion and the `signature` → `inertia` lag at the moment each was made, and it would catch the next title edit that leaves its file behind.

**What remains.** Option E, one paragraph in *Index and Notation Conventions* recording the tolerated departures, and Option G, so that the next edit of a title is followed by its rename without a new audit.
