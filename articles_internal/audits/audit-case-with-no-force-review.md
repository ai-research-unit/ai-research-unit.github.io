# __Record: The Second Review of "The Fluid Equations of the Case With No Force"__

*Status of this file.* **Internal note, filed 2026-11-29, not an article.** This is the review record of `articles_physics/the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities.md`. It is kept here because a published article may carry its physics but not the history of its editing: every item below is either fixed in the body or answered as not-an-error, and none of it is reprinted in the article. See `audit-appendix.md` for the rule.

*Outcome.* **Accepted with revisions; all four substantive items applied the same day.** The one that mattered was item 1 — a genuine error of mine, not of the parent.

---

## 1. The missing $[A,E]$ term in the Gauss law — **a real error, mine, now fixed**

**The report.** The transported equation is $\partial\!\cdot\!F_{a}=-g_{4}f_{abc}A_{b}F_{c}+g_{4}j_{a}$, so its temporal component carries the self-interaction; the Gauss law was quoted as $\partial\!\cdot\!\vec E_{a}=g_{4}j_{a,t}$, without it.

**The check.** The parent is not at fault: its Euler equation (`su4-fluid-equations`, §*The Euler Equation*) is already covariant, $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=+g_{4}j_{a,\jmath}$, and its §*The Gauss Law Is the Constraint* likewise writes $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath t}=+g_{4}j_{a,t}$. **The dropped $D\to\partial$ was introduced by this article when it flattened the two forms into a table.**

**Why it mattered more than a sign.** The article's spine is "four statements are one equation at four index ranges". A Gauss law without the commutator is not the temporal component of the row above it, so the spine was broken by the row that was supposed to demonstrate it.

**The fix.** Both tables and the constraint summary now carry it, in structure-constant form so the coefficient is visibly the same in every row:

$$\partial\!\cdot\!\vec E_{a}=-g_{4}f_{abc}A_{b,\imath}E_{c,\imath}+g_{4}j_{a,t},\qquad \partial\!\cdot\!\vec E_{a}=0\ \text{at}\ g_{4}=0 .$$

Two paragraphs were added: that the fourth row is the third at $\jmath=t$ and *therefore* carries the commutator, and that the case's constraint is simplified twice — the source goes (second substitution) and the covariant divergence becomes ordinary (first substitution).

**A notation gap the fix exposed.** $\vec E_{a}$ was used in four places and defined in none; the parent defines it only mid-paragraph. A "two notations, fixed once" paragraph in §*Introduction* now gives $E_{a,\imath}=F_{a,\imath t}$ and the weighted divergence.

## 2. "Two substitutions" and where $F\to\mathrm{d}A$ sits — **applied**

Item 1 of the two-item list now reads: $D_{\imath}\to\partial_{\imath}$ — *and the curvature with it*, $F=\mathrm{d}A-ig_{4}[A,A]\to\mathrm{d}A$, since $F$ is built from $D$ and nothing else. The answer was already a row of the "what survives" table; it is now also a clause where a reader meets the claim.

## 3. The numeric checks — **replaced by the exact statements they were measuring**

The two checks carried $7.2\times10^{-16}$ and $3.6\times10^{-13}$ against $38.9$ with no stated seed, field configuration, quartic or norm. The provenance had been in a section removed earlier, so the digits were unreproducible decoration — worse than nothing in an article whose style is "every number is checkable".

Both are now stated as the identities they illustrate:

| # | was | is |
|---|---|---|
| 13 | the centre acts trivially on $\Xi$ ($7.2\times10^{-16}$) | $e^{i\alpha}\Xi e^{-i\alpha}=\Xi$ **identically**, so the centre's current vanishes identically |
| 14 | $\lVert[\nabla_{\Xi}V,\Xi]\rVert=3.6\times10^{-13}$ against $38.9$ | $[\nabla_{\Xi}V,\Xi]=0$ **identically**, because $\nabla_{\Xi}V$ is a polynomial in $\Xi$ when $V$ is built from traces |

This is stronger than a measurement and needs no configuration. **The general lesson, for the corpus:** a float that demonstrates an identity should be printed as the identity; if the number must be printed, its configuration must be printable with it.

## 4. Wording — **both applied**

- The four-statement table is now uniformly in structure-constant form, $-g_{4}f_{abc}A_{b}X_{c}$ with $X\in\{j,F,\vec E\}$, with the commutator form $+ig_{4}[\cdot,\cdot]$ named once in the following paragraph. The "in components" sentence in §*Reading one* now points at that term with $X=j$.
- The label-degeneracy row is restated at the right strength: the free operator is blind to $a$ at either value of $g_{4}$; what the structure constants break at $g_{4}\ne0$ is the **interaction**, helped by a label-dependent source. A paragraph follows that says so and adds that at $g_{4}=0$ the equation is label-blind in every term.

## Also found while checking

The Summary still said "with rigid vortex lines", contradicting the corrected §*Vortex lines, and how far rigid goes* — a leftover of the overstatement the previous round fixed in the body. Now "vortex lines that superpose rather than stretch".

---

## State after the round

| | |
|---|---|
| word count | 7,162 → 7,622 |
| h2 | 16 (unchanged) |
| tables | 30, all columns consistent |
| displays | balanced; no unpaired `$` |
| dead links | none |
| `audit-appendix.py` | 0 violations in `articles_physics` |
