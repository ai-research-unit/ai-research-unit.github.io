# __Migration Cell: From the Cell Operator to the Corpus Gradient__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **A working instruction, proved on one article.** It tells an editor how to take one article that uses a cell operator — a product $L_aR_b$ of a left and a right multiplication — and rewrite every derivative in it as the corpus gradient, leaving one edited file and changing nothing else. The numbers in §6 and §8 are measured on the article it was first run on, *The Spectral Triple of the Algebra*, where the rewrite touched 183 lines of 555 and changed no verified number.

*What the file is not.* It is not a licence to sweep the corpus. One article per run, one file edited, and every other site found is reported rather than repaired.

*The reader's contract, in five lines.*

1. **Inventory before editing.** Pass 1A and pass 1B of §3 and §4 both run before a single line is rewritten.
2. **Never classify from a grep.** The grep proposes candidates; the definition decides. This is stated once and it is the rule the whole pass rests on.
3. **Never introduce a new letter for the gradient.** The conventions' $\tilde\nabla$, $\tilde\nabla^\natural$ and $\Box$ are the only spellings.
4. **Never fake what the gradient cannot do.** No one-field first-order massive equation, and no claim that $\tilde\nabla^2=\Box$.
5. **Verify by computation, not by argument.** Every number touched is recomputed and reported as a number.

## 1. The Task, and the Article That Is Gone

Rewrite one article that uses a cell operator ($L_aR_b$ products) so that every derivative is the corpus gradient. Produce one edited file. Change nothing else.

The article *The Gradient, the D'Alembertian and the Cell Operator* is retired: it was deleted from `articles_physics` and from the menu. Do not read it, do not cite it, and do not restore it. The gradient and the d'Alembertian are in items 2 and 5 of §2 and in *The Biquaternion D'Alembertian and Its Green's Functions*; the cell operator has no home article any more, which is the point of the migration.

## 2. Read First, in This Order

1. `PLAN.md`.
2. `articles_physics/operator-and-calculus-conventions.md`.
3. `articles_physics/algebra-and-element-conventions.md`.
4. `articles_physics/matrix-representations-conventions.md`, only the $L$ and $R$ definitions.
5. The article you are rewriting.

## 3. Pass 1A: What Is Written

List every occurrence of the offending operator with file and line:

```
grep -nE 'L_\{|R_\{' ARTICLE
grep -nE '\^\{\\mathrm\{(axf|pau)\}\}' ARTICLE     # corpus marker for a cell display
grep -nE 'cells?\b' ARTICLE                        # prose admission
grep -nE '\\gamma_[0-9]' ARTICLE                   # gamma realisation of cells
```

For each hit, record which equation it belongs to, what it computes, and whether the surrounding prose depends on it being a cell — "the cells anticommute", "$\mathrm{End}_{\mathbb C}(\mathbb B)$ has dimension sixteen", "the four exist there".

Do not start rewriting until this list is complete.

**Calibration, measured on this corpus.** 411 physics articles, 2 362 maths articles; 110 physics files contain both `L_{` and `R_{`, and 100 carry the axf marker; 285 files say "cell" somewhere; 121 print a gamma subscripted by a number. The same grep over `articles_maths` hits 366 files and is nearly all noise: there $L$ and $R$ are the ordinary left and right multiplications of a general algebra, checked in `adjoints-in-a-commutative-involutive-algebra.md`, which uses $L_a$ with $L_a^\dagger=L_{\sigma(a)}$ and no second side.

**Consequence.** Never classify from the grep. The grep only proposes candidates. Classify by the definition, in pass 1B.

## 4. Pass 1B: What Was Renamed

**Why this pass exists.** A cell is a product of one left and one right multiplication, and a product can be renamed. The grep of §3 finds the ones still written as products; the renamed ones survive it untouched. In the spectral triple article the grep for "cell" found the prose and the honest operators, and every genuine two-sided cell was hidden behind a glyph: $E_4$, $E_k$, $C$, $\gamma_\mu[\cdot]$. Nothing in the equations said $L$ or $R$.

So the search has two passes. 1A finds what is written. 1B finds what was renamed. Do both; 1A alone will report the article clean when it is not.

A name is a hidden cell when its definition puts one element on the left and one on the right:

```
grep -nE '=[^$]{0,24}L_\{' ARTICLE | grep -E 'R_\{'
```

**Aliases actually found in this corpus**, glyph on the left, $LR$ product on the right. The definitions are quoted from the articles, not paraphrased:

| glyph | definition | frame |
|---|---|---|
| $iC_\mu$ | $-L_{e_\mu}R_{e_k(\mu)}$ | Euclidean |
| $c_\mu$ | $L_{ie_\mu}R_{e_\nu(\mu)}$ | Majorana |
| $\Gamma_k$ | $iL_{e_k}R_{e_y}$ | gamma |
| $G_k$ | $iL_{e_k}R_{e_y}$ | the same, another article |
| $S_{ab}$ | $\tfrac14[iL_{e_a}R_{\cdot},iL_{e_b}R_{\cdot}]$ | spin, a commutator of cells |
| $S_{0k}$ | $\tfrac{i}{2}L_{e_k}R_{e_z}$ | spin |
| $U$, $Q$, $B$ | rotation and boost operators | frame |
| $V^{\mathrm{vol}}$ | $-iL_{e_t}R_{e_z}=-iR_{e_z}$ | chirality |
| $E_4$, $E_k$, $C$, $\chi$, $P$, $\gamma_\mu[\cdot]$ | the spectral triple article | spectral triple |

The list is not closed. Any glyph is a candidate, and the more an article uses one, the more likely it is a cell.

**Read the first three definitions again and note what is wrong with two of them.** $c_0=R_{ie_x}$ and $\Gamma_t=iR_{e_x}$ carry one element, not two, and an article calls them frame cells anyway. The false cell whose second element is $e_t$ is the commonest shape of all, because $e_t$ is the identity. Expect to find it in the notation table, already asserted, in any article that uses a frame.

## 5. The Four Questions

For every operator symbol in the article that is neither one of the four units nor a scalar, ask in this order.

**Q1. Element or map?** Can it be multiplied into the algebra, as $\chi F$ is? If it acts on a field and the product with the field is written as an action and never as a product, it is a map, and a map on the algebra is a sum of cells.

**Q2. Which side?** Compute the commutator with the eight elementary actions $L_{e_\mu}$ and $R_{e_\mu}$. All four $[\cdot,R_{e_\mu}]=0$ gives a left action. All four $[\cdot,L_{e_\mu}]=0$ gives a right action. Neither gives a genuine two-sided cell. Both gives a central element, which is a scalar and has nothing to migrate.

**Q3. Which element?** A single left action is $L_b$ and a single right action is $R_b$. Find $b$ and write the action out: $\Xi\to b\Xi$, or $\Xi\to\Xi b$.

**Q4. Is the second element dead?** $L_{e_t}$ is the identity of the algebra, so $L_{e_t}R_b=R_b$. Two of the eight operators of the spectral triple article collapse this way, and what had been written as a cell was a single right action. Correct the definition; do not preserve the shape.

## 6. The Fingerprint: Eight Numbers That Decide

Measured on the spectral triple article. Operators as $4\times4$ arrays on $\mathbb B$, units in the order $e_t,e_x,e_y,e_z$; entries are $\max|[\cdot,L_{e_\mu}]|$ and $\max|[\cdot,R_{e_\mu}]|$.

```
-i R_ez         L 0 0 0 0    R 0 2 2 0    right action
i R_ez          L 0 0 0 0    R 0 2 2 0    right action
-L_ez           L 0 2 2 0    R 0 0 0 0    left action
i R_ex          L 0 0 0 0    R 0 0 2 2    right action
-L_ex R_ey      L 0 0 2 2    R 0 2 0 2    TWO-SIDED
-L_ez R_ey      L 0 2 2 0    R 0 2 0 2    TWO-SIDED
i L_et R_ex     L 0 0 0 0    R 0 0 2 2    right action (L_et dead)
-i L_et R_ez    L 0 0 0 0    R 0 2 2 0    right action (L_et dead)
```

Eight numbers decide every case. To reproduce them on another article, use the quaternion multiplication of the corpus and

```python
def fp(M):
    return ([abs((M@L(a)-L(a)@M)).max() for a in range(4)],
            [abs((M@R(a)-R(a)@M)).max() for a in range(4)])
# L(0)=R(0)=identity, L(1..3), R(1..3) from e_x,e_y,e_z
```

## 7. The Traps Found in Practice

**Side flip.** $-iR_{e_z}$ and $-L_{e_z}$ are different operators, and a charge-conjugation claim is usually made about one of them only. In the spectral triple article $\chi$ and $C$ differ exactly this way, and the transposition signs differ with them — $(-,-,+,-)$ for $C$. Check the side before reusing a sentence that was written about the other one.

**Dead first element.** See Q4. It is the commonest silent degeneration.

**Glyph collision.** $\mathbb D$ is the pair operator on $\mathbb B+\mathbb B$ in *Operator and Calculus Conventions* and must not be reassigned to a cell. Check every glyph against the notation table of the conventions before using its usual meaning.

**Frame bracket, and what it does not mean.** $X[\mathbb M_-]$ is a **frame label** defined in *Frame and Metric Conventions*: the object $X$ read in the material frame, not $X$ restricted to the subspace $\mathbb M_-$. The distinction is not pedantry. Tested on the sector itself, $\mathbb M_-=\mathbb C e_-$ with $e_-=(1-i\vec e_z)/2$: $C=-L_{\vec e_z}$, $\chi=-iR_{\vec e_z}$ and $\gamma_5=-iR_{\vec e_z}$ keep the sector, while $E_1$, $E_2$, $E_3$, $C_\mu$ and all four $\gamma_\mu$ send $e_-$ out of it, residual $0.5$. So the bracket cannot be read as a restriction, and it must not be deleted for being one. What is wrong in the articles is the other thing: the frame image $\gamma_\mu[\mathbb M_-]$ is **defined** as a two-sided cell, and that definition is in the conventions themselves.

**Two meanings of the same bracket.** $\gamma_\mu[\mathbb M_-]$ with a Greek index is the Clifford image; $\gamma_a[\mathbb M_-]$ with a Latin index is the Lorentz factor of particle $a$, a scalar, as in $d\tau_a=dt'/\gamma_a[\mathbb M_-]$. Same glyph, same bracket, different object. Do not migrate the second one and do not renumber it.

**Prose admission is not a definition.** An article may say once that it is "written in cells" and then never show one. That single sentence is the strongest signal in the corpus and is worth grepping on its own.

## 8. The Cost of One Article

Per article: list every operator glyph, answer Q1 to Q4, then decide per glyph whether it is a single side (write the action out), two-sided (keep it, but name both elements), or not a map at all (a matrix, keep it as a matrix and say so).

In the spectral triple article that was eight glyphs, six reducible and two genuinely two-sided, and the rewrite touched 183 lines of 555 without changing a single verified number.

## 9. Step 2: The Gradient Replaces the Operator

$$\tilde\nabla=e_t\frac{d}{dQ_t}+e_x\frac{d}{dQ_x}+e_y\frac{d}{dQ_y}+e_z\frac{d}{dQ_z},$$

$$\tilde\nabla^\natural=\sum_\mu\epsilon_\mu e_\mu\frac{d}{dQ_\mu},\qquad \Box=\tilde\nabla\tilde\nabla^\natural=\frac{d^2}{dQ_t^2}+\Delta_Q,$$

and on the material sector $\Delta-c^{-2}d^2/dt'{}^2$. Define these once, explicitly, in the introduction or the notation table. Never introduce a new letter for the gradient.

## 10. Step 3: The Translation Table

| the source's form | the corpus form |
|---|---|
| $dF=0$ | $\tilde\nabla\tilde F=0$ |
| $iR_{e_x}d/dQ_0$ | the $e_t$ term of $\tilde\nabla$, with $d/dQ_t=-(i/c)d/dt'$ |
| $iL_{e_k}R_{e_y}d/dQ_k$ | $\vec e_k\,d/dQ_k$, for $k=x,y,z$ |
| $d\Xi\,\omega$ | $(\tilde\nabla\Xi)(-\vec e_z)$ |
| $d\cdot J$ | $\langle\tilde\nabla,\tilde J\rangle$, written as an explicit contraction |
| plane wave: symbol $\tilde K=k_0-i\vec k$ | $\tilde Kf=0$ and $\tilde K^\natural\tilde K=k_0^2-\lvert\vec k\rvert^2$ |

State the source's own equation as "the source's own equation" and translate once. Do not display the cell form anywhere, not even quoted.

## 11. Step 4: Do Not Fake What the Gradient Cannot Do

The cell operator existed to give one first-order operator with scalar square, so that a single field could carry a mass. In the algebra $\tilde\nabla^2$ is not scalar, because $e_t$ commutes with the spatial units and mixed derivatives add. Therefore:

- the free equation stays first order, one field: $\tilde\nabla\tilde F=0$;
- the massive equation becomes the chiral pair
$$\tilde\nabla\tilde\Xi_{\mathrm{sp},R}=m\tilde\Xi_{\mathrm{sp},L},\qquad \tilde\nabla^\natural\tilde\Xi_{\mathrm{sp},L}=m\tilde\Xi_{\mathrm{sp},R}.$$

Say this explicitly in the text. Do not write a one-field first-order massive equation, and do not claim $\tilde\nabla^2=\Box$. Delete any prose that argued from the cells' anticommutation or from the dimension of $\mathrm{End}_{\mathbb C}(\mathbb B)$.

## 12. Step 5: Keep Quoted Source Notation, Fixed and Flagged

Keep the source's letters where they are part of a quoted result, but define them in the biquaternion algebra: $\omega=-\vec e_z$, $\omega^2=-e_t$, the pseudoscalar. The source's "$i$" **is** $\omega$, not the corpus's central $i$. Say so once, keep $\omega$ for it, and keep the central $i$ free. Watch both traps:

- **symbol collision:** $\mathbb D$ means the pair operator on $\mathbb B+\mathbb B$ in *Operator and Calculus Conventions*. It is not the cell operator, and it is not reassigned.
- **side error:** the source's spin plane acts on the right, $\Xi\to-\Xi\vec e_z$. The left action $-e_z\Xi$ is a different element. Check the side in every occurrence.

## 13. Step 6: Signs That Depended on the Old Frame

Raised-index frames give the negative of the Cartesian curl and gradient. After switching to $\tilde\nabla$, recompute every sign that was justified by "the source's convention". A Beltrami case: $\mathrm{curl}\vec W=+\Omega\vec W$ in the corpus's gradient, while the source prints a minus. Keep the honest sign and one sentence explaining the difference.

## 14. Step 7: Delete What Was Pure Cell Construction

If a whole section — a gamma-matrix realisation, an $\mathrm{End}_{\mathbb C}(\mathbb B)$ discussion — exists only to house the cells, delete it and say in the report that you did. Remove its entries from Further Reading and from the notation table. Do not leave dangling cross-references or §-pointers to deleted sections.

## 15. Step 8: Verify

**(a)** `grep -nE 'R_\{|L_\{|L_\{e_t|frame cell|gamma_' ARTICLE` must be empty.

**(b)** `grep -noE '\\partial[^/]' ARTICLE`: only $d/dQ$, $d/dt'$, $d/dx$ and the like may remain. No $\partial F$, no $\partial\Xi$, no $\partial\cdot J$.

**(c)** Count delimiters: display-math pairs even, inline `$` even, braces balanced.

**(d)** Re-verify every numeric or algebraic claim you touched, by direct computation, not by argument. The example that matters: for several null $k$, left multiplication by $\tilde K$ on the six bivector components has rank 4, kernel dimension 2, and $f^2=0$ on the whole kernel. Report the numbers.

**(e)** Re-read the article once for leftover claims that are now false.

**(f)** Close the hidden-$LR$ audit. Every operator symbol left in the article is one of: an element of the algebra, an action written as $\Xi\to\ldots$, or a matrix declared to be one. No glyph is an undefined map. Show this as a list, one line per symbol, in the report.

**(g)** Re-run Q2 on each operator whose side the text asserts, and confirm the sides still agree with the fingerprint. A pass that changed a definition without rechecking the sentences that call it "left" or "right" leaves the prose inverted.

**(h)** Confirm that no bracket of the form $G[\cdot]$, if one survives, is glossed as a restriction to a subspace. It is not one.

## 16. The Rules of the Edit

- Edit the one file in place. Do not create variants, backups or "fixed" copies.
- Do not touch any other article, even if it has the same problem. Report it.
- Do not commit, do not push, do not write any memory or plan file.
- Keep the article's structure, voice and length unless a section must go.
- State in the report what you replaced, what you deleted, which signs you changed, and what you verified numerically.

## 17. The Report Format

0. **The hidden-$LR$ audit.** One line per operator symbol, with its fingerprint and its verdict: element, left, right, two-sided, or matrix. This goes first, because it is the part the grep cannot check and the reader cannot verify from the diff.
1. **Inventory.** Number of cell occurrences, files, lines, split into the ones written as products and the ones found only by pass 1B.
2. **Translation applied.** Old form to new form, one line each.
3. **Deletions.** Sections and index entries removed, with the reason.
4. **Sign changes.** Old to new, with the reason.
5. **Verification.** Each check of §15 and its result.
6. **Open items.** Anything you could not fix under the conventions, stated as an open item.

## Summary

**One article, two passes, one operator family.** A cell is a product of a left and a right multiplication; the article is clean only when every such product is either written out as an action or replaced by the gradient.

- The grep finds what is written, never what was renamed. 110 physics files contain both `L_{` and `R_{`, 100 carry the axf marker, 285 say "cell", and 121 print a numbered gamma — and the renamed cells survive all four greps.
- Four questions decide every glyph: element or map, which side, which element, and whether the second element is $e_t$ and therefore dead.
- Eight numbers settle the side: the commutator fingerprint against $L_{e_\mu}$ and $R_{e_\mu}$.
- The traps are named and each has been met: the side flip, the dead first element, the $\mathbb D$ collision, the frame bracket that is not a restriction, the Greek and Latin $\gamma[\mathbb M_-]$, and the prose admission that is not a definition.
- The gradient has a fixed spelling, and the mass is the chiral pair. Nothing is faked.
- One verified run: eight glyphs, six reducible, two genuinely two-sided, 183 lines of 555 touched, no number changed.

## Summary of Notation

| symbol | reading |
|---|---|
| $L_a$, $R_a$ | left and right multiplication by $a$ on the algebra |
| a cell | a product $L_aR_b$; two-sided when both factors act |
| $e_t$ | the identity of the algebra; $L_{e_t}$ is dead |
| $\tilde\nabla$, $\tilde\nabla^\natural$, $\Box$ | the corpus gradient, its natural adjoint, and the d'Alembertian |
| $\omega=-\vec e_z$ | the pseudoscalar; the source's "$i$" |
| $X[\mathbb M_-]$ | the frame label: $X$ read in the material frame, not a restriction |
| the fingerprint | the eight commutator maxima that name the side |
