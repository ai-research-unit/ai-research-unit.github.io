# Audit of the Letters

*What this file is.* One row per glyph, with its sense and its count, for the two published collections. It is a measurement, not a rule. The reserved letters and the reserved element glyphs open the file in two tables of their own, each with a column for the reserved sense and a column for every other sense, so that a non-empty second column reads as a violation. Where a row disagrees with a rule of the conventions articles, the row is evidence and the rule is a claim, and the gap is listed in §*The Gaps*.

*There is no history here, and no interest in one.* What this file states is the corpora as they stand. A count that disagrees with the corpus is a defect and is overwritten, not annotated. A repair is reported as the state it leaves, never as the change it made. No row carries a date, an age, or a note on what it used to say, because a reader who wants the corpus wants the count, and a reader who wants the past has the repository. Two things survive an edit and only two: the glyph and its sense. Every number beside them is read again from the files.

*Scope.* `articles_maths/*.md`, 2 633 files, and `articles_physics/*.md`, 679 files. Only the math delimiters are read, `$…$` and `$$…$$`; prose is not counted. A word inside a display is not counted letter by letter: the contents of `\mathrm{…}`, `\text{…}`, `\operatorname{…}`, `\mathbb{…}`, `\mathcal{…}` and their kin are excluded, so that `\mathrm{opp}` adds no `p`. An upright group that carries a subscript is read only through that subscript, and the subscript is a **label** (§*The Labels*). 812 157 spans in total, and **1 973 609** glyph occurrences inside them: 1 410 812 in the maths corpus, 562 797 in the physics corpus.

*How the counts are made.* One occurrence is one glyph between two math delimiters, or one Greek command. Each occurrence is filed under the mark that follows it and under its nesting: **bare** (no mark), **marked** (a subscript of its own), **exponent** (a superscript of its own), **index** (inside the subscript or the superscript of another glyph), **accented** (under `\vec`, `\tilde`, `\bar`, `\hat`, `\breve`, `\check`, `\dot` or `\ddot`). An accent overlaps the other four files and is not a fifth file. So $c^2$ is filed as an exponent, $e_x$ as marked, $\lambda_i$ as marked with the label `i`, and the $i$ of $\lambda_i$ as an index.

*What the reading costs.* The assignment of a mark to a sense is an interpretation, not a datum: a subscript may carry two senses, and a bare letter may be generic or may be a named object. The four context files are exact; the sense column is approximate.

*What is not here.* The blackboard letters `\mathbb{B}`, `\mathbb{R}`, `\mathbb{C}`, `\mathbb{H}`, `\mathbb{F}`, `\mathbb{Z}`, `\mathbb{N}`, `\mathbb{K}`, and the calligraphic ones, are objects of their own, tabulated in *Algebra and Element Conventions*, §*Summary of Notation*. The 699 upright labels are in §*The Labels*. The alphabets that are not LaTeX commands are in §*The Unicode Letters*.

## The Reserved Letters

*How the two columns are read.* **Reserved** counts the occurrences of the glyph that carry the role the conventions reserve for it. **Other** counts the occurrences that carry a different sense, and a non-empty **Other** is a **violation** of the rule, in that many sites. Both are counted inside the math delimiters only, as the rest of this file is. A glyph that a corpus does not reserve stands as `—` in the **Reserved** column, and its whole total stands in **Other** without a verdict of violation: the maths corpus reserves eight letters and the physics corpus eleven, and the difference is stated in the conventions articles.

| glyph | role | reserved (maths) | reserved (physics) | other (maths) | other (physics) | verdict |
|---|---|---:|---:|---:|---:|---|
| `\theta` | angle | 8 865 | 11 739 | 0 | 0 | clean in both, the label split naming the kind of angle |
| `\varrho` | scale | 3 023 | 3 099 | 0 | 0 | clean in both |
| `\nu` | wave number | 2 158 | 8 957 | 3 038 | 264 | **violated in both**: the index use, 3 302 sites |
| `\lambda` | wavelength | — | 95 | 21 317 | 88 | **violated in maths**: the eigenvalue, 21 317 sites; 88 in physics are a coupling, a cutoff and `\lambda_{\mathrm{vev}}` |
| `\eta` | eigenvalue | 1 482 | 1 076 | 0 | 0 | clean in both |
| `i` | scalar imaginary | 16 223 | 19 252 | 20 640 | 3 111 | **violated in both**: the index `_i` and `_{i}`, where `\imath` belongs |
| `c` | speed of light | — | 11 362 | 14 354 | 0 | maths does not reserve it, and its 14 354 sites are a generic constant or a count; physics is clean |
| `\Phi`, `\Psi` | sectors | 6 141 | 40 010 | 69 | 16 | clean: the 85 lowercase sites are the rule's own example in the conventions articles |
| `\tau` | proper time | — | 1 666 | 5 001 | 19 | maths does not reserve it; 19 in physics, the slots `\tau_{\mathrm{dmp}}` and `\tau_{\mathrm{spn}}` |
| `m` | mass | — | 11 700 | 15 748 | 85 | maths does not reserve it; 85 in physics, the field slot `m_{\mathrm{fld}}` |

Three rows of the table need a word, because a reader will otherwise read them as errors of counting.

The **`i`** row is the largest violation of the two tables. The index is written `\imath` and `\jmath` in the physics corpus and `i` in the maths corpus. The occurrence that carries the index is the one nested in a subscript, 20 640 in maths and 3 111 in physics; an $i$ in a superscript, as in $e^{i\theta}$, stays the imaginary unit and is counted as reserved.

The **`c`** row reads as a violation only because the maths corpus does not reserve the letter. A corpus that excludes physics has no speed of light to reserve, and the row is evidence for the scoping of *Reserved Letters Conventions*, not a defect of the articles. The **`\tau`** and **`m`** rows are the same case: the maths corpus does not reserve either, and both are measured there for completeness.

The **`\Phi`, `\Psi`** row is clean. No display of either corpus puts a lowercase glyph where a sector belongs. The 85 lowercase sites that the **Other** column carries all sit in the eight conventions articles, in the sentence of §*Sectors* that forbids them, and the five objects that a lowercase would blur are written with a glyph of their own.

## The Reserved Element Glyphs

The four families of *Reserved Letters Conventions*, §*Reserved Element Glyphs* are measured the same way. The field family is reserved in the physics article, and the maths corpus spends it too, so its maths column carries counts and no reservation. A potent is reserved when it carries the tag, so `\Pi_{\mathrm{id}}` and `\Pi_{\mathrm{nil}}` count as reserved and a bare `\Pi` does not. The root is the character, and the command that prints the majuscule is not counted as the character.

| glyph | role | reserved (maths) | reserved (physics) | other (maths) | other (physics) | verdict |
|---|---|---:|---:|---:|---:|---|
| `Q` | generic element | 70 734 | 17 957 | 0 | 247 | clean in maths; 247 in physics, the labelled non-element senses `Q_{\mathrm{qnt}}`, `Q_{\mathrm{amp}}`, `Q_{\mathrm{Had}}` |
| `\xi`, `Ξ` | generic field | 1 994 | 13 864 | 65 | 4 271 | **violated in both**: the majuscule written with the command `\Xi`, 4 271 times in physics and 65 in maths, instead of the character `Ξ` |
| `Ζ` | root | 2 670 | 346 | 0 | 0 | clean in both; the case rule splits the character and the pure root carries the arrow |
| `\Pi` | potent | 6 452 | 4 264 | 9 157 | 2 114 | **violated**: the bare form, 723 in maths and 312 in physics; of the remainder the projection `\Pi_\pm` is permitted, and a numbered or a labelled form is read from its subscript |
| `\pi` | the number | 13 407 | 15 210 | 911 | 79 | **violated**: `\pi_{\mathrm{id}}` and `\pi_{\mathrm{nil}}`, potents written with the number's glyph, 990 sites |

The `\Pi` shape is spent three ways, and the tag is what separates them. In maths, of 15 609 occurrences, 6 452 carry the tag `\mathrm{id}` or `\mathrm{nil}` and are reserved, 723 are bare and forbidden, and the remaining 8 434 carry a sign, a number or a label. Of the sign, `\Pi_\pm` is the projection and is permitted; a numbered or a labelled form is read from its subscript. In physics the same three figures are 4 264, 312 and 1 802.

In the same way, of the 14 318 occurrences of `\pi` in maths, 911 are a potent carrying a tag and 13 407 are the number, 8 300 of them bare; in physics the same two figures are 79 and 15 210, 11 042 of them bare.

The **`\xi`, `Ξ`** row is the only defect of the table that is typographic. The field is written correctly in 15 858 sites, and the other column is the same object written with the command `\Xi` rather than the character `Ξ`. The conventions forbid the command, because the majuscule of the field is meant to be read at a glance and never resolved against the element $X$; the repair is one token for one character, and it changes no sense.

## The Violations, in Order of Cost

*How a violation is repaired.* The preferred repair is a **more appropriate letter that is not reserved**: the object moves to a glyph that names it better, and no glyph of §*The Reserved Letters* and §*Reserved Element Glyphs* is spent on it. A letter already bound in the display is never the answer, and a second sense on a reserved glyph is never the answer either. Where no such letter is free — because every nearby glyph is taken, or because the object has no customary letter — the fallback is a **rare letter with a long subscript**: a glyph the corpus seldom uses, carrying a subscript that spells the sense out in full, `\digamma_{\mathrm{…}}` being the model. The two rules are ordered: the appropriate letter first, the rare letter and the long subscript only when the first fails.

| rank | violation | sites | the fix |
|---:|---|---:|---|
| 1 | `i` as an index | 23 751 | `_i`, `_{i}` become `_\imath`, `_{\imath}`; 20 640 in maths and 3 111 in physics |
| 2 | `\lambda` as an eigenvalue, maths | 21 317 | the spectrum moves to `\eta`, the article titles included |
| 3 | `c` as a generic constant, maths | 14 354 | not a defect of the articles but of the scoping; a corpus without physics keeps `c` free |
| 4 | `\Xi` instead of the character `Ξ` | 4 336 | the token becomes the character; 4 271 in physics and 65 in maths |
| 5 | `\nu` as an index | 3 302 | the index moves to `\imath`; 3 038 in maths and 264 in physics |
| 6 | bare `\Pi` | 1 035 | the tag `\mathrm{id}` or `\mathrm{nil}`; 723 in maths and 312 in physics |
| 7 | `\pi` as an untagged potent | 990 | the potent becomes `\Pi_{\mathrm{id}}` or `\Pi_{\mathrm{nil}}`; 911 in maths and 79 in physics |
| 8 | `Q` as a named slot, physics | 247 | the slot leaves the Q family and takes `\digamma` with its label |

The first three rows are five sixths of the outstanding work. Ranks 1 and 2 are mechanical: one glyph moves to another, and no sentence changes. Rank 2 is the only row that moves an object into one of the eleven reserved scalars, and it is allowed for the reason the rule exists: the object is the eigenvalue and `\eta` is the eigenvalue's own letter, so the repair removes a second sense rather than adding one. Every other row follows the preferred repair and spends no reserved glyph. Rank 4 is typographic and changes no sense. Rank 8 is the fallback class, where the object leaves a family that does not own it and takes `\digamma` with a long subscript.

*The lowercase is not a row.* `\phi`, `\varphi` and `\psi` occur 85 times in the two corpora, every one of them inside the eight conventions articles, where §*Sectors* has to print the glyph to forbid it. No article carries one. Two draft files that carry no `.md` suffix lie outside the scope of this file and still print the glyph at 13 sites. The five objects those glyphs name are written with a glyph of their own: the wavefunction $Ξ_{\mathrm{wfn}}$, the potential $\xi_{\mathrm{pot}}$, the map $\digamma_{\mathrm{map}}$, the formula of logic $\digamma_{\mathrm{fml}}$, the totient $\digamma_{\mathrm{tot}}$, and the rotation angle $\digamma_{\mathrm{ang}}$.

## Latin Lowercase

| glyph | maths | physics | contexts, maths; physics | sense |
|---|---:|---:|---|---|
| `a` | 49 566 | 7 752 | bare 25 136, marked 5 451, exponent 3 417, index 15 562, accented 563; bare 2 722, marked 1 915, exponent 398, index 2 717, accented 779 | a generic element of a ring, algebra or group |
| `b` | 22 270 | 5 779 | bare 11 422, marked 1 791, exponent 1 237, index 7 820, accented 295; bare 1 226, marked 865, exponent 132, index 3 556, accented 574 | a second generic element, or an entry of a bilinear form |
| `c` | 14 354 | 11 362 | bare 7 747, marked 3 016, exponent 577, index 3 014, accented 219; bare 6 293, marked 1 478, exponent 2 720, index 871, accented 266 | the speed of light in physics, a generic constant or a count in maths |
| `d` | 10 988 | 4 822 | bare 7 168, marked 1 388, exponent 674, index 1 758, accented 51; bare 3 064, marked 316, exponent 841, index 601, accented 189 | the differential, or a dimension |
| `e` | 48 882 | 34 519 | bare 4 378, marked 35 136, exponent 4 038, index 5 330, accented 18 511; bare 610, marked 28 331, exponent 1 806, index 3 772, accented 19 137 | the four units, Euler’s number, the elementary charge |
| `f` | 28 086 | 2 595 | bare 21 737, marked 3 141, exponent 1 716, index 1 492, accented 761; bare 1 134, marked 641, exponent 132, index 688, accented 118 | a generic function, or a named function slot |
| `g` | 16 115 | 3 757 | bare 11 525, marked 1 534, exponent 1 137, index 1 919, accented 375; bare 1 336, marked 1 682, exponent 287, index 452, accented 30 | a metric coefficient, or a coupling constant |
| `h` | 10 506 | 9 807 | bare 7 366, marked 1 783, exponent 607, index 750, accented 281; bare 6 527, marked 2 165, exponent 951, index 164, accented 1 162 | the Planck constant, or the informational time |
| `i` | 36 863 | 22 363 | bare 15 364, marked 406, exponent 453, index 20 640, accented 390; bare 18 589, marked 23, exponent 640, index 3 111, accented 504 | the scalar imaginary |
| `j` | 15 551 | 3 536 | bare 6 895, marked 315, exponent 476, index 7 865, accented 153; bare 526, marked 844, exponent 14, index 2 152, accented 297 | the second imaginary unit of the split and reduced layers |
| `k` | 30 910 | 4 294 | bare 13 088, marked 455, exponent 443, index 16 924, accented 110; bare 1 092, marked 630, exponent 233, index 2 339, accented 14 | a field, or the space index |
| `l` | 2 370 | 1 920 | bare 608, marked 42, exponent 7, index 1 713, accented 52; bare 771, marked 53, exponent 22, index 1 074, accented 165 | a length, a line, or an orbital index |
| `m` | 15 748 | 11 785 | bare 8 149, marked 1 905, exponent 279, index 5 415, accented 45; bare 3 623, marked 1 942, exponent 1 271, index 4 949, accented 256 | the mass in physics, a count or the inertia index in maths |
| `n` | 66 290 | 4 122 | bare 27 147, marked 1 695, exponent 2 098, index 35 350, accented 485; bare 1 850, marked 590, exponent 104, index 1 578, accented 249 | a count, a natural number, or a degree |
| `o` | 262 | 69 | bare 197, marked 0, exponent 0, index 65, accented 1; bare 61, marked 1, exponent 5, index 2, accented 0 | little-$o$ of an asymptotic expansion |
| `p` | 18 834 | 7 810 | bare 9 410, marked 2 012, exponent 1 252, index 6 160, accented 1 041; bare 3 789, marked 2 317, exponent 602, index 1 102, accented 2 819 | a momentum, a prime ideal, or the $p$ of $p$-adic |
| `q` | 38 281 | 4 356 | bare 19 819, marked 13 387, exponent 1 928, index 3 147, accented 13 968; bare 2 489, marked 1 354, exponent 244, index 269, accented 1 192 | the real generic element of the $Q$ family, or a coordinate |
| `r` | 13 885 | 16 663 | bare 6 426, marked 1 548, exponent 805, index 5 106, accented 101; bare 7 767, marked 5 745, exponent 403, index 2 748, accented 1 200 | a radius, a coordinate, a ring element, or a remainder |
| `s` | 12 287 | 6 332 | bare 7 250, marked 1 882, exponent 455, index 2 700, accented 231; bare 1 742, marked 3 085, exponent 284, index 1 221, accented 1 970 | the scalar of a spin, an entropy, or a total |
| `t` | 35 533 | 26 944 | bare 10 374, marked 1 580, exponent 1 534, index 22 045, accented 67; bare 1 421, marked 27, exponent 50, index 25 446, accented 40 | time, and the temporal slot |
| `u` | 25 481 | 10 463 | bare 14 814, marked 4 384, exponent 2 228, index 4 055, accented 4 009; bare 4 129, marked 5 441, exponent 345, index 548, accented 8 165 | the unit element of a polar decomposition, a velocity, or a coordinate |
| `v` | 15 685 | 4 922 | bare 10 591, marked 2 619, exponent 763, index 1 712, accented 1 577; bare 2 697, marked 1 357, exponent 443, index 425, accented 2 214 | a velocity or a coefficient |
| `w` | 5 945 | 1 317 | bare 4 640, marked 679, exponent 137, index 489, accented 257; bare 762, marked 367, exponent 72, index 116, accented 410 | a generic element, a weight, or a frequency |
| `x` | 73 781 | 14 009 | bare 44 274, marked 7 535, exponent 6 070, index 15 902, accented 556; bare 2 112, marked 1 349, exponent 193, index 10 355, accented 151 | the first space coordinate |
| `y` | 29 729 | 9 678 | bare 17 650, marked 1 267, exponent 1 325, index 9 487, accented 181; bare 751, marked 148, exponent 36, index 8 743, accented 136 | the second space coordinate |
| `z` | 16 421 | 10 907 | bare 6 585, marked 895, exponent 598, index 8 343, accented 618; bare 924, marked 312, exponent 60, index 9 611, accented 75 | the third space coordinate, or a complex variable |

## Latin Uppercase

| glyph | maths | physics | contexts, maths; physics | sense |
|---|---:|---:|---|---|
| `A` | 57 350 | 9 043 | bare 37 612, marked 7 798, exponent 5 831, index 6 109, accented 1 411; bare 4 056, marked 3 684, exponent 444, index 859, accented 3 785 | an operator, a matrix, an algebra, or a vector potential |
| `B` | 20 140 | 5 792 | bare 13 037, marked 2 220, exponent 2 653, index 2 230, accented 469; bare 3 133, marked 1 132, exponent 783, index 744, accented 1 782 | an algebra, or a magnetic field |
| `C` | 10 617 | 2 831 | bare 4 772, marked 3 206, exponent 1 629, index 1 010, accented 194; bare 823, marked 1 166, exponent 145, index 697, accented 230 | a set, a curve, or a capacitance |
| `D` | 9 748 | 3 476 | bare 6 385, marked 1 994, exponent 992, index 377, accented 397; bare 1 065, marked 1 676, exponent 420, index 315, accented 246 | a differential operator |
| `E` | 17 280 | 7 056 | bare 6 908, marked 9 023, exponent 659, index 690, accented 143; bare 4 169, marked 2 082, exponent 440, index 365, accented 2 796 | energy, or a matrix unit |
| `F` | 15 820 | 7 355 | bare 10 955, marked 2 459, exponent 1 245, index 1 161, accented 458; bare 4 404, marked 2 128, exponent 272, index 551, accented 3 344 | a field strength, a functor, or a force |
| `G` | 20 321 | 3 165 | bare 15 111, marked 1 969, exponent 986, index 2 255, accented 231; bare 1 468, marked 1 354, exponent 251, index 92, accented 195 | a group, a propagator, or Newton’s constant |
| `H` | 18 672 | 6 000 | bare 8 977, marked 3 363, exponent 3 602, index 2 730, accented 408; bare 2 170, marked 2 422, exponent 138, index 1 270, accented 2 867 | a Hamiltonian, a Hilbert space, the Heaviside step, or a Hermitian part |
| `I` | 12 327 | 2 148 | bare 7 933, marked 3 226, exponent 576, index 592, accented 35; bare 641, marked 1 442, exponent 27, index 38, accented 12 | the identity, an interval, or an index set |
| `J` | 9 421 | 3 601 | bare 5 691, marked 2 291, exponent 830, index 609, accented 43; bare 1 440, marked 1 877, exponent 197, index 87, accented 1 566 | a complex structure, a current, or a Bessel function |
| `K` | 14 546 | 886 | bare 9 127, marked 2 523, exponent 1 181, index 1 715, accented 304; bare 339, marked 384, exponent 76, index 87, accented 82 | a field, a kernel, or a kaon |
| `L` | 29 363 | 6 625 | bare 6 451, marked 18 008, exponent 3 279, index 1 625, accented 285; bare 1 555, marked 2 015, exponent 277, index 2 778, accented 1 389 | left multiplication, a Lagrangian, or a frame label |
| `M` | 32 454 | 5 128 | bare 14 076, marked 15 781, exponent 1 604, index 993, accented 403; bare 1 652, marked 3 103, exponent 325, index 48, accented 682 | a matrix, a module, a manifold, or a Kraus operator |
| `N` | 11 113 | 4 887 | bare 8 586, marked 1 026, exponent 489, index 1 012, accented 125; bare 3 537, marked 892, exponent 162, index 296, accented 653 | a norm, a number, or a normaliser |
| `O` | 2 030 | 610 | bare 1 859, marked 142, exponent 10, index 19, accented 7; bare 489, marked 73, exponent 44, index 4, accented 27 | the orthogonal group, or big-$O$ of an expansion |
| `P` | 13 707 | 3 694 | bare 6 779, marked 4 990, exponent 943, index 995, accented 399; bare 1 634, marked 1 756, exponent 114, index 190, accented 2 211 | a projector or a projection, or a momentum |
| `Q` | 70 734 | 18 204 | bare 27 943, marked 35 522, exponent 2 139, index 5 130, accented 37 607; bare 8 609, marked 7 838, exponent 841, index 916, accented 12 974 | the generic element of the $Q$ family |
| `R` | 30 415 | 10 515 | bare 14 223, marked 11 039, exponent 2 085, index 3 068, accented 454; bare 1 872, marked 5 210, exponent 193, index 3 240, accented 2 424 | right multiplication, a ring, a radius, or a remainder |
| `S` | 19 021 | 8 130 | bare 8 590, marked 3 493, exponent 5 878, index 1 060, accented 315; bare 3 712, marked 3 457, exponent 748, index 213, accented 2 191 | an action, a spin, or an entropy |
| `T` | 27 385 | 3 867 | bare 12 612, marked 4 550, exponent 4 259, index 5 964, accented 182; bare 1 456, marked 1 720, exponent 171, index 520, accented 74 | a tensor, a transpose, a period, or a temperature |
| `U` | 9 404 | 6 261 | bare 5 555, marked 2 106, exponent 937, index 806, accented 1 970; bare 2 201, marked 3 117, exponent 778, index 165, accented 5 356 | a unitary element, a potential, or a Lorentz slot |
| `V` | 16 786 | 3 555 | bare 10 595, marked 4 273, exponent 1 010, index 908, accented 332; bare 1 952, marked 1 183, exponent 82, index 338, accented 1 374 | a vector space, a potential, or a volume |
| `W` | 5 222 | 2 482 | bare 3 546, marked 819, exponent 517, index 340, accented 195; bare 1 022, marked 682, exponent 135, index 643, accented 226 | work, the $W$ boson, or a Wigner function |
| `X` | 31 302 | 2 007 | bare 22 504, marked 3 219, exponent 2 441, index 3 138, accented 1 762; bare 1 409, marked 236, exponent 233, index 129, accented 923 | a topological space, or a generic space |
| `Y` | 7 389 | 1 291 | bare 6 237, marked 302, exponent 313, index 537, accented 292; bare 477, marked 389, exponent 49, index 376, accented 111 | a hypercharge, or a Bessel function |
| `Z` | 4 266 | 2 324 | bare 3 355, marked 605, exponent 144, index 162, accented 71; bare 1 524, marked 456, exponent 78, index 266, accented 392 | a partition function, the $Z$ boson, or an atomic number |

## Greek Lowercase

| glyph | maths | physics | contexts, maths; physics | sense |
|---|---:|---:|---|---|
| `\alpha` | 28 511 | 2 870 | bare 15 785, marked 1 748, exponent 981, index 9 997, accented 307; bare 1 439, marked 474, exponent 103, index 854, accented 138 | a generic scalar, or a multi-index in maths |
| `\beta` | 4 076 | 3 935 | bare 3 153, marked 236, exponent 135, index 552, accented 76; bare 2 736, marked 463, exponent 317, index 419, accented 313 | a second generic scalar, or $\beta=v/c$ |
| `\gamma` | 4 191 | 5 709 | bare 2 197, marked 1 241, exponent 87, index 666, accented 39; bare 2 083, marked 3 259, exponent 226, index 141, accented 35 | the gamma matrices, or the Lorentz factor |
| `\delta` | 5 952 | 3 761 | bare 3 004, marked 2 168, exponent 165, index 615, accented 36; bare 2 038, marked 1 449, exponent 235, index 39, accented 75 | the Kronecker delta, a variation, or a Dirac delta |
| `\epsilon` | 1 694 | 3 599 | bare 1 114, marked 222, exponent 55, index 303, accented 0; bare 1 757, marked 1 303, exponent 113, index 426, accented 24 | the Levi-Civita symbol, a small parameter, or permittivity |
| `\varepsilon` | 5 885 | 2 919 | bare 4 023, marked 1 121, exponent 338, index 403, accented 50; bare 800, marked 2 071, exponent 35, index 13, accented 64 | a small parameter, or the Levi-Civita symbol |
| `\zeta` | 6 664 | 1 354 | bare 4 515, marked 1 436, exponent 247, index 466, accented 559; bare 868, marked 307, exponent 52, index 127, accented 269 | a complex variable, a damping ratio, or a state label |
| `\eta` | 1 482 | 1 076 | bare 1 041, marked 277, exponent 69, index 95, accented 73; bare 168, marked 863, exponent 27, index 18, accented 32 | the eigenvalue, reserved |
| `\theta` | 8 865 | 11 739 | bare 3 468, marked 3 319, exponent 49, index 2 029, accented 32; bare 2 176, marked 8 222, exponent 99, index 1 242, accented 304 | the angle, reserved |
| `\vartheta` | 474 | 376 | bare 7, marked 360, exponent 0, index 107, accented 0; bare 65, marked 270, exponent 1, index 40, accented 15 | a named angle, a theta function, or a congruence |
| `\iota` | 1 666 | 25 | bare 802, marked 724, exponent 49, index 91, accented 21; bare 9, marked 16, exponent 0, index 0, accented 1 | an inclusion or a comparison map, or the Clifford map |
| `\kappa` | 1 320 | 2 271 | bare 932, marked 234, exponent 86, index 68, accented 6; bare 1 621, marked 407, exponent 220, index 23, accented 138 | a curvature or a coupling |
| `\varkappa` | 563 | 638 | bare 66, marked 477, exponent 7, index 13, accented 24; bare 350, marked 163, exponent 104, index 21, accented 39 | a Lyapunov exponent, a curvature, or a coupling |
| `\lambda` | 21 317 | 183 | bare 11 062, marked 7 367, exponent 962, index 1 926, accented 528; bare 59, marked 123, exponent 1, index 0, accented 0 | the wavelength in physics, the eigenvalue in maths (forbidden) |
| `\mu` | 13 838 | 2 585 | bare 4 316, marked 1 551, exponent 222, index 7 749, accented 237; bare 1 726, marked 421, exponent 361, index 77, accented 244 | the space index in maths, permeability, the muon, or a measure |
| `\nu` | 5 196 | 9 221 | bare 1 548, marked 450, exponent 160, index 3 038, accented 54; bare 80, marked 8 874, exponent 3, index 264, accented 1 569 | the wave number, reserved |
| `\xi` | 133 | 3 842 | bare 80, marked 44, exponent 5, index 4, accented 4; bare 1 797, marked 1 573, exponent 245, index 227, accented 249 | the generic field, physics |
| `\omicron` | 1 | 808 | bare 0, marked 0, exponent 0, index 1, accented 0; bare 0, marked 787, exponent 0, index 21, accented 30 | the electrostatic potential, a Higgs component, an angle |
| `\pi` | 14 318 | 15 289 | bare 8 367, marked 4 018, exponent 656, index 1 277, accented 1 303; bare 11 541, marked 657, exponent 2 664, index 427, accented 741 | the number, or a potent written with the number’s glyph (forbidden) |
| `\varpi` | 89 | 485 | bare 38, marked 38, exponent 8, index 5, accented 0; bare 87, marked 372, exponent 10, index 16, accented 27 | a twistor spinor, a coupling slot, or the symplectic form |
| `\rho` | 8 309 | 5 437 | bare 4 072, marked 3 182, exponent 454, index 601, accented 64; bare 1 864, marked 2 247, exponent 158, index 1 168, accented 152 | a density, a representation, a charge slot, or a regulator |
| `\varrho` | 3 023 | 3 099 | bare 2 271, marked 488, exponent 242, index 22, accented 18; bare 2 075, marked 12, exponent 992, index 20, accented 19 | the scale, reserved |
| `\sigma` | 21 834 | 3 279 | bare 12 961, marked 4 564, exponent 817, index 3 492, accented 431; bare 924, marked 1 568, exponent 119, index 668, accented 52 | the Pauli matrices, a cross-section, a covariance, or an entropy |
| `\varsigma` | 4 484 | 539 | bare 3 333, marked 33, exponent 107, index 1 011, accented 1; bare 126, marked 387, exponent 18, index 8, accented 47 | a conjugation or a sign map |
| `\tau` | 5 001 | 1 685 | bare 3 437, marked 892, exponent 195, index 477, accented 46; bare 1 146, marked 251, exponent 158, index 130, accented 78 | the proper time in physics, a generic parameter in maths |
| `\upsilon` | 202 | 454 | bare 43, marked 156, exponent 2, index 1, accented 0; bare 135, marked 255, exponent 3, index 61, accented 13 | a placeholder index, a Rindler time, or a coordinate |
| `\phi` | 7 | 6 | bare 6, marked 0, exponent 0, index 1, accented 0; bare 6, marked 0, exponent 0, index 0, accented 0 | forbidden lowercase; the residual sites are the rule's own example in the conventions articles |
| `\varphi` | 4 | 4 | bare 3, marked 0, exponent 0, index 1, accented 0; bare 4, marked 0, exponent 0, index 0, accented 0 | forbidden lowercase; the residual sites are the rule's own example in the conventions articles |
| `\chi` | 2 978 | 307 | bare 1 648, marked 1 066, exponent 100, index 164, accented 156; bare 217, marked 32, exponent 50, index 8, accented 37 | a character, a susceptibility, or an Euler characteristic |
| `\psi` | 58 | 6 | bare 31, marked 13, exponent 12, index 2, accented 0; bare 5, marked 0, exponent 0, index 1, accented 0 | forbidden lowercase; the residual sites are the rule's own example in the conventions articles |
| `\omega` | 8 070 | 5 014 | bare 4 631, marked 1 842, exponent 821, index 776, accented 98; bare 2 866, marked 1 344, exponent 492, index 312, accented 452 | an angular frequency, a solid angle, or a domain |
| `\digamma` | 8 727 | 2 096 | bare 5, marked 8 355, exponent 0, index 367, accented 195; bare 10, marked 2 059, exponent 0, index 27, accented 113 | the unnamed scalar, its sense in the subscript |
| `\ell` | 3 944 | 706 | bare 1 523, marked 1 454, exponent 520, index 447, accented 8; bare 184, marked 251, exponent 30, index 241, accented 10 | a length, a line, or an index |
| `\imath` | 129 | 27 480 | bare 5, marked 120, exponent 0, index 4, accented 85; bare 186, marked 1, exponent 0, index 27 293, accented 287 | the space index |
| `\jmath` | 293 | 8 817 | bare 275, marked 10, exponent 7, index 1, accented 8; bare 223, marked 28, exponent 0, index 8 566, accented 55 | the second space index |
| `\aleph` | 134 | 0 | bare 0, marked 72, exponent 0, index 62, accented 1; bare 0, marked 0, exponent 0, index 0, accented 0 | the cardinal $\aleph_0$ |

## Greek Uppercase

| glyph | maths | physics | contexts, maths; physics | sense |
|---|---:|---:|---|---|
| `\Gamma` | 4 142 | 1 843 | bare 3 005, marked 750, exponent 108, index 279, accented 45; bare 1 129, marked 611, exponent 24, index 79, accented 175 | the gamma matrices, the Gamma function, a decay width, or a graph |
| `\Delta` | 3 906 | 800 | bare 2 393, marked 1 167, exponent 270, index 76, accented 79; bare 66, marked 732, exponent 0, index 2, accented 1 | the Laplacian, a difference, a discriminant, or a $\Delta$ baryon |
| `\Theta` | 603 | 433 | bare 503, marked 51, exponent 25, index 24, accented 115; bare 366, marked 8, exponent 25, index 34, accented 10 | a map, an involution, or a theta function |
| `\Lambda` | 4 156 | 951 | bare 1 734, marked 1 288, exponent 1 087, index 47, accented 60; bare 576, marked 160, exponent 186, index 29, accented 30 | the cosmological constant, or the exterior power $\Lambda^k$ |
| `\Xi` | 65 | 4 271 | bare 46, marked 13, exponent 6, index 0, accented 11; bare 2 142, marked 1 025, exponent 643, index 461, accented 3 913 | the field written with the command, where the character `Ξ` belongs |
| `\Pi` | 15 609 | 6 378 | bare 748, marked 14 301, exponent 80, index 480, accented 7 999; bare 317, marked 5 731, exponent 19, index 311, accented 5 347 | the idempotent and the nilpotent, reserved |
| `\Sigma` | 5 094 | 1 048 | bare 1 284, marked 3 508, exponent 179, index 123, accented 64; bare 294, marked 699, exponent 13, index 42, accented 231 | a sum, a covariance, a Pauli-basis entry, or a generator |
| `\Upsilon` | 0 | 1 361 | bare 0, marked 0, exponent 0, index 0, accented 0; bare 24, marked 1 280, exponent 9, index 48, accented 1 361 | the wave-number element $\tilde\Upsilon_\Phi$ |
| `\Phi` | 5 097 | 26 105 | bare 1 624, marked 1 076, exponent 127, index 2 270, accented 922; bare 221, marked 77, exponent 49, index 25 758, accented 6 657 | the material sector, reserved |
| `\Psi` | 1 044 | 13 905 | bare 176, marked 88, exponent 7, index 773, accented 23; bare 33, marked 4, exponent 5, index 13 863, accented 3 168 | the informational sector, reserved |
| `\Omega` | 6 205 | 1 260 | bare 3 879, marked 949, exponent 686, index 691, accented 111; bare 806, marked 318, exponent 107, index 29, accented 246 | a solid angle, a curvature, a domain, or a Lorentz slot |

## The Labels

699 distinct upright labels occur across the two corpora, 298 in maths and 520 in physics, and 119 of them occur in both. They are always in the form `_{\mathrm{…}}`. The letter says the object, the label says which one, and the label is where the corpus's discipline actually lives. The thirty most frequent, with the sense read from the corpus:

| label | maths | physics | sense |
|---|---:|---:|---|
| `id` | 6 607 | 4 121 | idempotent, a potent element |
| `map` | 7 603 | 6 | a map, a functional or a Hermitian form |
| `nil` | 2 420 | 1 151 | nilpotent |
| `rpd` | 918 | 2 470 | rapidity, the boost angle |
| `axf` | 1 879 | 980 | axis-free, the frame of the matrices |
| `pau` | 927 | 949 | Pauli, the Pauli frame of the matrices |
| `pha` | 625 | 1 205 | phase |
| `fop` | 12 | 1 285 | Fock operator |
| `num` | 1 | 1 179 | number, as in a number density |
| `axr` | 497 | 590 | the axis of a rotation |
| `fn` | 911 | 15 | function, the free glyph |
| `lor` | 10 | 789 | Lorentz |
| `pot` | 0 | 765 | potential |
| `tot` | 127 | 575 | total, the sum of a part |
| `gau` | 1 | 683 | Condition |
| `scl` | 2 | 665 | scale, on an idempotent |
| `fml` | 665 | 0 | a formula of logic |
| `opp` | 595 | 10 | opposite algebra |
| `kraus` | 0 | 518 | Kraus operator |
| `C` | 471 | 18 | a named slot of the letter `C`: a Choi matrix, a vertex angle, a chain |
| `crd` | 296 | 59 | coordinate |
| `dua` | 1 | 341 | dual angle |
| `qnt` | 0 | 326 | quantised, a slot of the quantum reading |
| `cpl` | 0 | 308 | coupling |
| `pwp` | 0 | 301 | the plane-wave phase |
| `cen` | 0 | 294 | central |
| `azm` | 1 | 278 | azimuth |
| `phb` | 279 | 0 | phase, the second of the two |
| `vac` | 3 | 270 | vacuum |
| `th` | 0 | 260 | thermal |

The label is a short word, three letters for choice, and the fallback `\digamma` carries one wherever a scalar has no glyph of its own. `\digamma` occurs 10 823 times and carries a label in 10 414 of them.

## The Unicode Letters

A third alphabet is written outside LaTeX, as literal code points. It bypasses every check the corpus runs on `\command` glyphs, and the only check that catches it is a scan of the source for a letter above U+007F inside a math span. Counted inside the math delimiters only, as the rest of this file is.

| code point | character | maths | physics | files (maths / physics) | sense |
|---|---|---:|---:|---|---|
| U+039E | `Ξ` | 1 861 | 10 022 | 186 / 297 | the generic field, `Ξ` and `\tilde{Ξ}` |
| U+03DA | `Ϛ` | 0 | 3 159 | 0 / 135 | the state, `\tilde{Ϛ}_\Psi` |
| U+0396 | `Ζ` | 2 670 | 346 | 113 / 71 | the pure root, `\vec{Ζ}` and `\tilde{Ζ}_{\mathrm{ad}}` |
| U+03D9 | `ϙ` | 0 | 2 935 | 0 / 142 | the coupling charge, `ϙ` of the minimal-coupling principle |
| U+03D8 | `Ϙ` | 4 | 448 | 2 / 34 | the Noether charge, `Ϙ=\int j_0\,d^{m-1}x` |
| U+00F6 | `ö` | 17 | 0 | 8 / 0 | an umlaut in a name of the bibliography |
| U+03DB | `ϛ` | 0 | 15 | 0 / 2 | the coupling charge of `ϙ`, written with the other stigma |
| U+00E9 | `é` | 11 | 2 | 4 / 2 | an accent in a name of the bibliography |
| U+03D1 | `ϑ` | 0 | 3 | 0 / 1 | the representative angle, where `\theta_{\mathrm{cph}}` belongs |
| U+03BE | `ξ` | 0 | 3 | 0 / 2 | the field, where `\xi` belongs |
| U+00E4 | `ä` | 1 | 1 | 1 / 1 | an umlaut in a name of the bibliography |
| U+03C7 | `χ` | 1 | 0 | 1 / 0 | the character `\chi^{(2,1)}_{(3)}`, written with the character |

Four of them compete with a command for the same object: `Ξ` with `\Xi`, `ξ` with `\xi`, `ϑ` with `\theta`, `χ` with `\chi`. Two compete with each other: `ϙ` and `ϛ` are one charge, the `ϙ` of the minimal-coupling principle and the `ϛ` of its twin. The three accented Latin letters are names of authors and are not glyphs of the algebra.

## The Gaps

1. **λ has two lives.** In physics, 95 sites, the wavelength, as the rule says. In maths, 21 317 sites, the eigenvalue: `\lambda_i`, `\lambda_\pm`, `\lambda_k`, the roots of a characteristic polynomial. The rule is written in both conventions articles and enforced in one. Either the maths corpus moves to `\eta`, or the rule is scoped to physics and the maths corpus gets a line of its own.
2. **ν is an index in maths.** 3 038 sites there are nested in a subscript or a superscript, and the wave number is claimed in only 2 158.
3. **The space index has five spellings.** *Reserved Letters Conventions* says the index is the dotless `\imath`, in both corpora. *Index and Notation Conventions* writes `\vec e_i`, `\gamma_i` and `\varepsilon_{ijk}` in its own statement of the rule, and its table of the slot lists `\imath` and `\jmath` beside `\mu`. §*Wavenumbers* of both conventions articles says "the space index is $k$". Measured: `\imath` 27 480 sites in physics and 129 in maths; `\jmath` 8 817 and 293; `\mu` 13 838 in maths and 2 585 in physics; `i` nested in a subscript 20 640 and 3 111; and `k` inside an index 16 924 and 2 339. Five spellings, three rules, and no file states the other four.
4. **h carries two objects in physics.** The Planck constant, bare, and the informational time `h_t`, a length. One letter, two senses, separated only by the subscript; both rows exist in *Physics Units and Common Elements Conventions*.
5. **e carries three.** The four units, the bulk of the 83 401 sites; Euler's number in $e^{i\theta}$; the elementary charge `e^\pm`. The first is told by the subscript, the second by the exponent, the third by the context.
6. **i and ı are two letters for one job.** The imaginary unit is `i` everywhere; the index is `i` in the maths corpus and `\imath` in physics. The index use of `i` is 20 640 sites in maths and 3 111 in physics (§*The Violations*, rank 1); the imaginary unit of an exponential is a superscript and stays reserved.
7. **ι is used where the rule forbids it.** *Index and Notation Conventions* says the letter carries no meaning and that a display introducing it is a defect. It occurs 25 times in physics, all as the Clifford map `\iota_{\mathrm{Cl}}`, and 1 666 times in maths.
8. **ο is documented twice and reserved nowhere.** 808 sites, all in physics: the electrostatic potential `\omicron_{\mathrm{pot}}`, the Higgs components `\omicron^\pm_{\mathrm{hgs}}`, an angle `\omicron_{\mathrm{ang}}`. *Physics Units and Common Elements Conventions* names it in passing, and no table of the conventions articles lists it.
9. **ϖ has two homes.** The twistor spinor `\varpi_{\mathrm{twz}}` and the Cartan weight, told apart by the label alone, 485 and 89 sites.
10. **Ξ is written with the command 4 336 times.** *Algebra and Element Conventions* fixes the majuscule of the field as the character `Ξ`, U+039E, and never the command that prints it. The corpus honours the rule 15 858 times and breaks it 4 336 times, and the break is silent: both spellings compile and only one reads as a glyph.
11. **The field family is missing from the maths conventions.** The maths corpus writes `Ξ` 1 861 times and `\xi` 133 times, and *Reserved Letters Conventions* of the maths article reserves three element families, $Q$, $Ζ$ and $\Pi$. The physics article reserves four and gives the field its own section. One sentence in the maths article closes the gap; until then the corpus is ahead of its own rule.
12. **The fallback has no register in maths.** `\digamma` occurs 8 727 times in maths against 2 096 in physics, and the maths conventions article names it as the scalar fallback without listing the labels it carries. The corpus has coined `\digamma_{\mathrm{map}}` and `\digamma_{\mathrm{fml}}`; a register of the labels is what makes the fallback readable, and only the physics article has one.

## How to Re-measure

The instrument is one pass, and it defines the four context files of §*How the counts are made*. Copy it to a temporary directory, run it from the root of the repository, and delete it afterwards.

```python
import bisect, collections, glob, re, unicodedata

UP = r'\\(?:mathrm|text|operatorname|mathbb|mathcal)\s*\{[^{}]*\}'
GREEK = set('alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota '
            'kappa varkappa lambda mu nu xi omicron pi varpi rho varrho sigma varsigma '
            'tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma '
            'Upsilon Phi Psi Omega digamma ell imath jmath aleph'.split())
ACC = {'vec', 'tilde', 'bar', 'hat', 'breve', 'check', 'dot', 'ddot'}
TOK = re.compile(UP + r'|\\([A-Za-z]+)|(?<![A-Za-z\\])([A-Za-z])(?![A-Za-z])')


def spans(txt):
    out, i, n = [], 0, len(txt)
    while i < n:
        if txt[i] == '\\':
            i += 2
            continue
        if txt[i] == '$':
            d = '$$' if txt.startswith('$$', i) else '$'
            k = j = i + len(d)
            while k < n:
                if txt[k] == '\\':
                    k += 2
                    continue
                if txt.startswith(d, k):
                    break
                k += 1
            if k >= n:
                break
            out.append(txt[j:k])
            i = k + len(d)
        else:
            i += 1
    return out


def arg(b, i):
    if i >= len(b):
        return '', i
    if b[i] == '{':
        d, j = 0, i
        while j < len(b):
            if b[j] == '{':
                d += 1
            elif b[j] == '}':
                d -= 1
                if d == 0:
                    return b[i + 1:j], j + 1
            j += 1
        return b[i + 1:], len(b)
    m = re.match(UP, b[i:]) or re.match(r'\\[A-Za-z]+', b[i:])
    return (m.group(0), i + m.end()) if m else (b[i], i + 1)


def glyphs(body):
    mask = [(m.start(), m.end()) for m in re.finditer(UP, body)]
    lo = [a for a, _ in mask]
    rng = []
    for m in re.finditer(r'[_^]', body):
        k = bisect.bisect_right(lo, m.start()) - 1
        if k >= 0 and mask[k][0] <= m.start() < mask[k][1]:
            continue
        rng.append((m.end(), arg(body, m.end())[1], body[m.start()]))
    rng.sort()
    start = [r[0] for r in rng]

    def where(p):
        k = bisect.bisect_right(start, p) - 1
        return rng[k][2] if k >= 0 and rng[k][0] <= p < rng[k][1] else '.'

    out, acc = [], None
    for m in TOK.finditer(body):
        name = m.group(1) or m.group(2)
        if m.group(2) is None and name not in GREEK:
            if name in ACC:
                acc = name
            continue
        j, sub, sup = m.end(), None, None
        while j < len(body) and body[j] in '_^':
            t, j2 = arg(body, j + 1)
            if body[j] == '_' and sub is None:
                sub = t
            if body[j] == '^' and sup is None:
                sup = t
            j = j2
        out.append((name, where(m.start()), sub, sup, acc))
        acc = None
    return out


def run(paths):
    per = collections.defaultdict(collections.Counter)
    uni = collections.Counter()
    labels = collections.Counter()
    spans_n = 0
    for f in sorted(paths):
        txt = open(f, encoding='utf-8').read()
        for body in spans(txt):
            spans_n += 1
            for ch in body:
                if ord(ch) > 127 and unicodedata.category(ch).startswith('L'):
                    uni[ch] += 1
            for name, ctx, sub, sup, acc in glyphs(body):
                c = per[name]
                c['total'] += 1
                if acc:
                    c['acc'] += 1
                if ctx == '.':
                    c['sub' if sub is not None else 'sup' if sup is not None else 'bare'] += 1
                elif ctx == '_':
                    c['low'] += 1
                else:
                    c['high'] += 1
                if sub and ctx == '.':
                    m = re.match(r'^\\[A-Za-z]+\{(.*?)\}', sub)
                    if m:
                        labels[m.group(1)] += 1
    return per, uni, labels, spans_n


for tag, paths in (('maths', glob.glob('articles_maths/*.md')),
                   ('physics', glob.glob('articles_physics/*.md'))):
    per, uni, labels, spans_n = run(paths)
    print(tag, spans_n, sum(v['total'] for v in per.values()), len(labels))
    print(dict(per['nu']))
```
