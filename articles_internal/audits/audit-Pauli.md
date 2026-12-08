# __Migration $axf$: Removing the Pauli Chain as a Tool, in Three Levels__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **A working instruction, not a record.** It tells an editor how to rewrite one article so that it never *uses* the Pauli chain as a tool, and then simplifies its equations in three passes: cells instead of arrays, then biquaternion objects instead of matrices.

*The reason of the migration is stated elsewhere*, in `articles_physics/why-axf-matrices-instead-of-pauli-and-gamma-matrices.md`. This file does not restate that reason; it enforces it.

*The reader's contract, in five lines.*

1. **Read all seventeen conventions files before writing.** There is no shortlist. A fact you did not look for is a fact you will restate.
2. **Cite a convention, never develop it.** A body paragraph that restates or derives a convention is deleted and replaced by a pointer, however correct it is.
3. **Naming is allowed, using is forbidden.** The article is about these objects, so it may name them; no forbidden object may appear in a formula that states a result, and no later step may depend on one.
4. **Enter the chain only by the subject test.** The chain object must be the grammatical subject and the sentence must be unwritable without it.
5. **Verify before reporting, from a script in `/tmp`.** Thirteen checks, each reported by number.

## 1. The Task, and the Article It Is Written For

Repository: `/home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit/`.

Rewrite one article so that it never uses the nine chain concepts as tools, then simplify its equations in three passes: cells instead of arrays, then biquaternion objects instead of matrices.

For this article the owned topics you will meet are:

- the four units and the coefficient basis, from *Algebra and Element*, both copies;
- the two slots, the four family letters, the strata and $C_\Pi$, from *Operator Family*;
- the derivative, the gradient, the two sides, $\mathbb D$ and $\Box$, from *Operator and Calculus*, both copies;
- the coordinate, the metric and the frame cells $\gamma_\mu[\mathbb M_-]$, from *Frame*, both copies;
- the four forms and their norms, from *Product and Form*;
- the sixteen cells, the conjugation $C_\Pi$ and the pau display, from *Matrix Representations*, both copies.

## 2. Read First: All Seventeen Conventions Files

`PLAN.md`, then the article, then **all seventeen** conventions files. Read them very carefully and completely, manually, one by one. There is no shortlist.

`articles_maths/`

- `algebra-and-element-conventions.md`
- `frame-and-metric-conventions.md`
- `index-notation-and-corpus-conventions.md`
- `matrix-representations-conventions.md`
- `norm-and-unitary-conventions.md`
- `operator-and-calculus-conventions.md`
- `operator-family-conventions.md`
- `product-and-form-conventions.md`
- `special-element-and-peirce-conventions.md`

`articles_physics/`

- `algebra-and-element-conventions.md`
- `frame-and-metric-conventions.md`
- `matrix-representations-conventions.md`
- `norm-and-pairing-conventions.md`
- `operator-and-calculus-conventions.md`
- `product-and-form-conventions.md`
- `special-element-conventions.md`
- `unit-index-and-notation-conventions.md`

## 3. House Rules

No git, no `build.py`, no subagents, no scratch files inside the repository — verify from `/tmp` and delete afterwards. Read the conventions before writing. Recompute every claim on at most 100 elements. Never sleep or poll.

## 4. Conventions Are Cited, Not Developed

The series fixes each convention once, in the files of §2. A body paragraph that restates or derives one is deleted and replaced by a pointer, however correct it is and however short. This holds for the unit, the form of an action, the composition of two actions, the generators of the frame, the coordinate and the metric, the d'Alembertian, the Dirac operator and its side, the trace, the conjugation, the sectors, and the two displays.

- A symbol that any of the seventeen files defines is that file's symbol. The article may name it and use it; it may not define it, derive it, or print its formula. The test is mechanical: grep the symbol in the seventeen files, and a hit in a definition or in a notation table means the article cites it.
- An article defines only what no conventions file owns.
- When the article needs a derived form, derive it from its own objects in the body, at the place of use, and say that it is a derived form.

## 5. Naming Versus Using

Naming is allowed and often required: the article is about these objects. Using is forbidden: no forbidden object may appear in a formula that states a result, and no later step may depend on one.

## 6. Forbidden as Tools: The Notation

1. The Pauli matrices, and the image of the algebra into two-by-two arrays.
2. The regular matrices in the Pauli display.
3. The five gammas as arrays outside the closing block.
4. The declared unit as a silent default.
5. The two projectors of that unit.
6. The fourfold split, its adapted basis and its scale.
7. The two-dimensional space of the older literature.
8. The column of two components, and the block split of that column.
9. The Clifford algebra.

## 7. Forbidden as Tools: The Names

"Spinor", "bispinor" and "spinor space" are forbidden as names for the field of the article. The word names the older literature's object, which is the column of an ideal, so it carries the ideal with it. Three forms are forbidden outright: "spinor space", "spinor index", and "spinor representation" as a claim about this algebra. See §14 for the subject test that replaces the word.

## 8. Forbidden as Machinery: The Idempotent

An idempotent is forbidden when it is used to split the algebra, to generate an ideal, to select a column, to grade an operator, to excuse a rank-one qualifier, or to write a block. See §9 item 6 for the one use that stays.

## 9. Allowed, in Order of Preference

1. An element of $\mathbb B$ and a product of elements, $aQb$, with no operator symbol.
2. A cell $L_aR_b$, only when the operator itself is the subject.
3. The units $e_t,e_x,e_y,e_z$; the structure constants; the conjugation $C_\Pi$.
4. Determinant, trace, spectrum, rank, signed permutations, diagonal entries.
5. An array, only where the array itself is the object of the sentence.
6. An idempotent, only where the idempotent is what the sentence is about: a pure state, a projector of a measurement, or a spectral projector of a Hermitian element read as an observable. This is the quantum-mechanical use, and it is the one exception to the idempotent rule.

## 10. The Subject Test

Enter the chain only where the chain object is the grammatical subject of the sentence and the sentence cannot be written without it. Declaring the object to be "the subject of the section" is not the test.

A Pauli array, a root, a Peirce basis, an ideal and a block fail the test whenever the sentence can name the element instead. An idempotent passes only as a state, by the three tests of §11. A spinor never passes: the word names a carrier, and the carrier of this article is $\mathbb B$.

## 11. The Idempotent, State or Device

The corpus's notation table gives one row for two things: "an idempotent or a pure state of the biquaternion layer, and the minimal left ideal it generates". An article carries the first half of that row and never the second. **That split of the corpus's own row is a decision of this instruction, not a reading of the corpus**, and it is recorded here in those words.

Three tests decide which half a sentence is using.

1. **The direction test.** A state idempotent carries a direction the state or the apparatus supplies, written as a symbol: $\pi(u)=\tfrac12(e_t+iu)$, with $u$ declared where it enters. A device idempotent imports the default unit: it is written with $e_z$ and nothing in the physics asked for $e_z$.
2. **The deletion test.** Delete the words after "and the ideal it generates" and read the sentence again. If it still says what it said, the idempotent was the object. If it collapses, the ideal was the object and the idempotent was the device.
3. **The carrier test.** If a column, a block, a tensor factor or a Peirce basis follows the idempotent, the idempotent was a device. A state needs one element and no second carrier. "Rank-one" is not a carrier: it is admissible where it names the rank of the element read as an operator, and it is the device's tell only where it is used to bring a column in behind it, as in "rank one, hence a column".

The observable is the same rule. A Hermitian element is an observable, and the idempotents of its spectrum are its outcomes. Write the element and its spectrum. Do not write the spectral projectors as a block, and do not write the observable as an array.

## 12. Level 1: Remove the Chain as a Tool

Apply the three levels in this order, and verify between them with the checks of §17.

**Level 1** states the axis as a property of the basis and nothing else.

- An operator is diagonal in a basis when each basis element is carried into a multiple of itself.
- In the coefficient basis the diagonal cells are the four squares, $e_te_t$, $e_xe_x$, $e_ye_y$, $e_ze_z$, and that set is unchanged by any permutation of the three spatial units.
- In a frame built on a declared unit $u$ the diagonal cells are four others: $e_te_t$, $e_tu$, $ue_t$, $uu$. The declared unit appears twice, time appears twice, the other two spatial units appear in none, and the set therefore changes when the units are permuted.
- Write the second row with $u$, not with $e_z$, so that no unit is privileged by the notation of the article itself.
- A state is an element of $\mathbb B$.
- Chirality is the label, two values, nothing else; see §14.
- The change of display is $C_\Pi$ conjugation, keeping trace, determinant, spectrum, rank and every product.

The argument closes here. No root, no projector, no split, no column is needed to say that the second row names the unit.

## 13. Level 2: Cells Instead of Arrays

**Level 2** turns every matrix equation into a cell equation.

- A cell with a $t$ slot collapses, because $e_t$ is the unit.
- Two of the five frame cells are single multipliers: $iR_{e_x}$ and $-iR_{e_z}$.
- An array may stay only where the array is the object: a comparison of two displays, the table of the sixteen cells, a sentence making the axis visible.
- Delete every sentence whose only content is which entry is nonzero.

## 14. Level 3: Biquaternion Objects, No Matrices

**Level 3** is the default target.

- Nothing is written $L_aR_b$. An action is written out: $Q\to aQb$.
- $e_t$ is the unit of the algebra: $e_tQ=Qe_t=Q$. Never $L_{e_t}=R_{e_t}=I$, which introduces two operators to say that 1 is 1.
- A state is a biquaternion. No column, no matrix product.
- Chirality is the subscript, and it takes two values. An element is $L$ or $R$:

| letter | the element is written | its value |
|---|---|---|
| $L$ | $Q_L$ | minus one |
| $R$ | $Q_R$ | plus one |

That is the whole definition. Do not write a formula for it. No map symbol, no square, no trace, no spectrum, no projector of the chirality half-sum, no half-sum splitting formula, no multiplication by a unit. Name the value; do not compute it. This bar is about the value; the measurement projector of §9 item 6 is a different object and stays.

$L$ is the minus value, which is the Dirac convention already in the corpus: in the display where the chirality cell is diagonal the $L$ part is the upper block, and that is $\tilde\Xi_{\mathrm{sp},L}$. Write $\tilde\Xi_{\mathrm{sp},L},\tilde\Xi_{\mathrm{sp},R}$ in a physics article and $Q_L,Q_R$ in a maths one. Nothing is renamed.

- The two values are exactly two, and only the zero element is both.
- The subscript is not reserved to states. It belongs to the object, so a general element, a product, a unit and a state all carry it.
- A product takes the letter of its right factor. Left multiplication keeps the letter. State these two facts in words if the article needs them.
- Do not write "sign", "parity", "grade", "handedness" or "chirality" for the value: the value is $L$ or $R$.
- The field is an element. Never call it a spinor. The test is the grammatical subject: if the subject of the sentence is the field of this article, the word spinor is wrong. Wrong: "the spinor is the column", "the spinor norm", "the spinor space", "the null spinor". Right: "the field", "the element $\tilde\Xi_{\mathrm{sp}}$", "the part $\tilde\Xi_{\mathrm{sp},L}$", "the norm of the element", "the zero divisor". One sentence may still name the older object where the older object is the subject, as in "the spinor of the older literature is that column". That sentence belongs in the closing block, never in a formula, and never as a definition of the field.
- "Bipotential", "bispinor" and "spinorial" are outside the vocabulary. If a source uses them, the source's word is reported in quotation, not adopted.
- Do not use a superscript $L$ or $R$: that is the regular matrix.
- The three uses of the letters stay apart: $L_a$ and $R_b$ name an element and label an operator; $M_4^L$ and $M_4^R$ carry a superscript and label an array; $Q_L$, $Q_R$, $\tilde\Xi_{\mathrm{sp},L}$, $\tilde\Xi_{\mathrm{sp},R}$ label the element.

## 15. Stop Rules

Do not simplify past a step you can verify. Keep one array per display where the article exists to compare displays. If Level 3 would remove an identity the reader needs, keep the Level 2 form and say so in the report.

## 16. Keep, and Do Not Touch

- The closing comparison block of *The AXF Matrices: Axis-Free, Integer Entries*, from §*The Dictionary* to §*The Rules of Use*, which by rule prints $\mathrm{pau}$ beside $\mathrm{axf}$; the rewrite stops at its door.
- The title, the menu entry in `physics.md`, and every cited article title.
- Every section whose sentences use no forbidden object as a tool, and the *Summary*.

*The section names were checked against the article on 2026-11-23.* Five names that an earlier draft of this list carried resolve to no heading anywhere in the corpus: *Three Ways to Write the Same Operator*, *Where the Gamma Formalism Remains the Right Tool*, *The Defect*, *The Axis-Free Display* and *What Changes and What Does Not*. The article's headings are *The Source Table*, *The Results in Brief*, *The Operator Behind the Array*, *The Interpretations*, *Why the Pauli and the Gamma Displays Are Refused*, *The Limits* and the *Summary*; the closing block is §*Migrating from the Pauli Framework*. A name that finds no heading is a stale instruction, and the named article is what decides.

## 17. Verify Before Reporting

Run these from a script in `/tmp`. Checks 1 to 4 test the algebra, checks 5, 5b, 6 and 12 test the page, and checks 7 to 10 test the conventions you rely on — they are not statements the article must make.

1. **Diagonal cells.** 4 in the coefficient basis, the four squares; 4 in a frame built on $u$, namely $e_te_t$, $e_tu$, $ue_t$, $uu$. Repeat for $u=x,y,z$.
2. **The arrays.** All sixteen coefficient-basis arrays are real, determinant 1, norm 2, orthogonal; only eight arrays of the other display are real.
3. **The conjugation.** $\det C_\Pi=-\tfrac14$, $C^\dagger C=I/2$, $C^{-1}=2C^\dagger$.
4. **The identities.** Every rewritten identity equals the original: 3 generic biquaternions, both sides, `allclose`, at most 100 evaluations.
5. **The glyph census of the body**, everything before the closing block: zero `pmatrix`, zero `gamma_`, zero `sigma_`, zero `Upsilon`, zero "ideal", zero "Clifford", zero "spinor", zero "bispinor", zero "bipotential", zero "Peirce", zero "idempotent" outside the state exception — all case-insensitive, all counted as whole words. Exemptions, each reported with its line: $C_\Pi$, a word inside a cited article title, and an idempotent that passed the three tests.
5b. **The idempotent audit.** List every occurrence of "idempotent", "projector" and "rank-one" in the body with the line, and mark each one state or device. Then apply the deletion test and the carrier test to each state. A device listed in the report is a failed migration.
6. **Operator symbols per section of the body.** A Level 3 section has zero `L_{` and zero `R_{`, except a cell the section is about, and except the chirality cell named once where chirality is the subject. The forbidden pattern is exactly $L_{e_t}=R_{e_t}=I$.
7. **Two values.** The conventions state two values and no more: 100 generic elements split uniquely with only zero common; a third value is a failure.
8. **The product law** on 100 pairs: the letter is the letter of the right factor.
9. **Left multiplication** keeps the letter, on 100 random left factors.
10. **Right multiplication:** the two units that preserve, the two that exchange.
11. **The page.** No new broken `.html` link, and every cited title still resolves.
12. **No restatement of a convention in the body.** Grep for "the series conventions", "the unit is", "compose by substitution", "an operator of its own", "anticommute pairwise". Then take every symbol the body defines and grep it in the seventeen conventions files: a hit in a definition or a notation table is a violation unless the body only names it. Report the symbol, the file that owns it, and the sentence.

## 18. The Report Format

Report any blocking difficulty; the sections replaced; each replacement sentence with the fact that supports it; the level reached on each section, 1, 2 or 3; the thirteen check results; and any claim you could not restate without a forbidden object. Do not invent a replacement; list it instead. For each idempotent kept, give its line, its three test results, and the direction symbol the state carries.

## Summary

**One article, three levels, one test.** The Pauli chain is allowed as a name and forbidden as a tool; the subject test is what separates the two, and the levels apply it in increasing severity.

- Nine notation items are forbidden as tools, three names are forbidden outright, and the idempotent is forbidden as machinery except as a state.
- The idempotent is split on a decision of this instruction, not on a reading of the corpus: the state half stays, the ideal half goes, and three tests decide which half a sentence uses.
- Level 1 states the axis as a property of the basis; Level 2 turns arrays into cells; Level 3 writes the action out as $Q\to aQb$ and the chirality as a subscript with two values.
- The letters are fixed: $L$ is minus, $R$ is plus, a product takes the letter of its right factor, and the value is never computed.
- Thirteen checks hold the result, four on the algebra and nine on the page and on the conventions.
- Stop where you can verify, and keep the Level 2 form rather than remove an identity the reader needs.

## Summary of Notation

| symbol | reading |
|---|---|
| $\mathbb B$ | the biquaternion algebra; the carrier of the article |
| $e_t,e_x,e_y,e_z$ | the four units; $e_t$ is the identity |
| $Q\to aQb$ | an action written out, with no operator symbol |
| $L_aR_b$ | a cell; allowed only when the operator is the subject |
| $Q_L$, $Q_R$ | the two values of the chirality subscript; minus and plus |
| $C_\Pi$ | the conjugation that changes the display and keeps trace, determinant, spectrum, rank |
| $\pi(u)=\tfrac12(e_t+iu)$ | a state idempotent carrying the direction $u$ |
| the subject test | the chain object must be the grammatical subject and the sentence unwritable without it |
