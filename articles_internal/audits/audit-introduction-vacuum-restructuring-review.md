# __Audit: Introduction to the Biquaternion Universe — The Vacuum Restructuring Entry__

*Status.* **A review, with the author's instruction applied.** Two articles were modified: `articles_physics/introduction-to-the-biquaternion-universe.md` (the vacuum-restructuring entry and five local corrections) and `articles_physics/ai-physics-review.md` (one new row in §*New Results*). No menu, build file, plan, agent file or git state was touched.

*What this file is for.* It records the finding that motivated the rewrite, the warrants for each clause of the replacement, the local corrections applied, and the issues that remain for the author's decision.

## 1. The Finding: the Entry Was a Placeholder

The reviewed entry read:

> - The **Vacuum restructuring**. A mechanism to transitionate from the Primordial Model to the Standard model.

It violates the contract stated immediately above the list — *each entry names the article that owns it and carries one status word* — and it gives no mechanism. It also contains the non-word *transitionate* and lowercases *Standard model*. The corpus has a two-operation account with a clear division of status, and the entry now states it.

## 2. The Replacement and Its Warrants

The new entry states the mechanism in the clauses below. The table gives the owner and the status of each.

| clause | warrant | status |
| --- | --- | --- |
| one vacuum at one scale $M_{\mathrm{VR}}$, two operations | *The Restructuring of the Primordial Model*; *Rank Five From Three*; *Matching at $M_{\mathrm{VR}}$* | theorem for the breaking, postulate for the arrival index |
| $iD=\operatorname{diag}(-3i,i,i,i)$ has spectrum $0^{9}\oplus(-4i)^{3}\oplus(+4i)^{3}$ | *The Restructuring of the Primordial Model*, §*The Breaking* | theorem |
| the kernel is $\mathfrak{u}(3)=\mathfrak{su}(3)_c\oplus\mathfrak{u}(1)_{B-L}$, dimension nine, rank three | same; *Classification of the Bosons in the Primordial Model* | theorem |
| the six moving directions are the leptoquark sextet, each at $M^{2}=32v^{2}$ in the array normalisation | *The Restructuring of the Primordial Model*; *Six Leptoquarks Above $M_{\mathrm{VR}}$* | theorem |
| six real scalar components become longitudinal modes | *The Restructuring of the Primordial Model* | theorem |
| the rank does not move, $3\to3$; the residual group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ | *The Restructuring of the Primordial Model* | theorem |
| the doublet index brings $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ and raises the rank $3\to5$ | *Rank Five From Three*, §*The Price* | postulate for the index; theorem for the rank arithmetic |
| no breaking can raise the rank | the rank lemma in *Rank Five From Three* and *The Centraliser, the Complement, and the Index* | theorem |
| the Lagrangian is one $\mathrm{SU}(4)$ theory at every scale | *The Restructuring of the Primordial Model*, closing section | interpretation of the construction |
| the Standard Model is the low-energy reading | *Matching at $M_{\mathrm{VR}}$* | interpretation |

**Recomputation.** On the fifteen traceless Hermitian generators with $D=\operatorname{diag}(-3,1,1,1)$, the adjoint action of $D$ has spectrum $0$ nine times and $\pm4$ three times each, so the article's $iD$ has $\pm4i$; the mass operator $2[D,[D,\cdot\,]]$ has eigenvalues $0$ nine times and $32v^{2}$ six times; the kernel is nine-dimensional. This reproduces the two numbers the entry uses.

**Closure count, qualified.** The corpus's statement $\dim[\mathfrak m,\mathfrak m]=9$ is a **complex** dimension: $\mathfrak m$ is a complex subspace of the complexified algebra, and its bracket span is $\mathfrak{u}(3)$ there. The real bracket span of the six real generators is $15$-dimensional, not $9$; it is still not the real $6$-dimensional closure of $\mathfrak{so}(4)$, so the no-go is unchanged. The new AI-review row writes *nine-dimensional over $\mathbb{C}$* to keep the two readings apart. The owner article still says $9$ without the qualification.

## 3. Local Corrections Applied

| location | before | after | reason |
| --- | --- | --- | --- |
| Introduction, positive elements | $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12\langle e_t\rangle_{*}$ | $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ | the one-argument star form is not defined; the convention fixes the value at $\tfrac12$ |
| Introduction, vacuum limit | $r'_t\mapsto i r'_t$ | $q'_t\mapsto i q'_t$ | the article defines $q'_t$; $r'_t$ is the thermal article's notation |
| Introduction, thermality | $i r'_t$ | $i q'_t$ | same |
| Introduction, Primordial Model | *fourth line The force* | *fourth line. The force* | missing sentence break |
| Introduction, thermality | *orbit … under a boost*; $\tilde\varsigma_\beta$ | *renormalised image … under the congruence by a boost*; $\tilde{Ϛ}_{\Psi,\beta}$ | the Gibbs state is a renormalised congruence, not a group orbit; the state glyph is the stigma |
| Introduction, four products | *The Four General Products: …* | *The Four Products: …* | the article's title has no *General* |

## 4. Findings Not Applied

These need the author's decision and were left untouched.

1. **Two stale citations in the Introduction.** *The Physical Interpretation of the 12 Products* and *The Born Rule from the Hermitian Form — Derivation and Comparison* have no article file or menu entry with those titles. The nearest current owners are `the-four-products-composition-probability-causality-and-the-indefinite-form.md` and `states-observables-and-the-born-weight.md`; the mapping should be confirmed before editing. The same sentences appear in `index.md`, so both copies must move together.
2. **The AI-review preamble is stale.** *The first row is the model itself … The second states the identification …* does not describe the table: the first row is *The two sectors* and the model is the fourth row. Not changed; it is framing prose and outside the requested finding.
3. **`matching-at-m-c.md`, dimension.** The inventory table says the group at $M_{\mathrm{VR}}$ has *dimension 12*. $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ has dimension $8+1=9$, and the same article says *nine massless vectors*.
4. **`matching-at-m-c.md`, mass.** The text says *the other six, the sextet, take $32v_C^{2}$*. The array-level value is $32v^{2}$; the physical value is $16g_4^{2}v_C^{2}$, which the same article's table uses.
5. **Internal summary, normalisation.** The internal summary gives $M_X^{2}=\tfrac12g_4^{2}v_C^{2}$, against $16g_4^{2}v_C^{2}$ in the restructuring, sextet and matching articles. This is a factor $32$.
6. **Closure dimension.** The owner article's $9$ is complex; the real invariant is $15$. The no-go holds either way, but the sentence is ambiguous unless *over $\mathbb{C}$* is added.

## 5. Suggested Strategy

1. **Treat the two applied edits as the delivery.** The vacuum entry is now self-contained and follows the list's contract; the AI-review row carries the same finding with the group and the status.
2. **Repair the stale citations in a separate pass.** Build a title-to-file map from the current menus, update the Introduction and `index.md` together, then run the outbound-link check. Do not guess the mapping from the old titles alone.
3. **Repair the three numerical inconsistencies in a separate particle-sector patch.** Use the mass-matrix article as the authority: array-level $32v^{2}$, physical $16g_4^{2}v_C^{2}$, $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ dimension $9$. The internal summary is not a public article, but it propagates the wrong coefficient.
4. **Decide the closure invariant's wording.** If the corpus wants the real dimension, write $15$; if it wants the complex dimension, write $9$ over $\mathbb{C}$. The theorem's conclusion does not move.
5. **Decide whether the Summary of Notation is exhaustive.** The new entry uses $M_{\mathrm{VR}}$, $D$ and $v$; the table does not list them, but it already omits symbols used elsewhere in §*New Results*. Add rows only if the table is meant to be complete.

## 6. Renaming Pass: The Model's Name

**Instruction applied.** Every public occurrence of *the $\mathrm{SU}(4)$ model* as the model's name was replaced by *the Primordial Model*, the name the owning article carries.

| file | occurrence |
| --- | --- |
| `ai-physics-review.md` | the §*New Results* row label, the vacuum-restructuring row, and three body sentences |
| `asymptotic-freedom-and-the-running-of-the-strong-coupling.md` | *no coupling of the … model* |
| `classification-of-the-bosons-in-the-primordial-model-…md` | *One model: **the …*** |
| `matching-at-m-c.md` | *At what scale does the … model stop* |
| `particle-spins-in-the-biquaternion-algebra-…md` | *In the … model the connection*; *Sixteen Weyl fields in the … model* |
| `the-census-above-m-c-…md` | *In this corpus's … model* |
| `the-mass-matrix-of-the-fifteen-connections.md` | *One model, the Primordial Model, set out in …* |
| `the-photon-as-the-unbroken-mixture.md` | *The … model adds a group* |
| `the-primordial-model-four-lines-fifteen-generators-one-declaration.md` | *neither evidence against the … model* |
| `the-rotors-of-the-fifteen-generators.md` | *the fifteen generators of the … model* |
| `the-symmetry-group-su1-of-the-force-free-case.md` | *the phrase "the … model"* |
| `internal-summary-physics-of-the-vacuum-restructuring.md` | *from the … model to the Standard Model* |
| `coupling-issues.md` | the table column and the summary sentence |

**Left as written.** `articles_internal/audits/audit-colors.md` §F7 says *the name is the $\mathrm{SU}(4)$ model*; that is a record of a past naming decision, not a use of the name, and rewriting it would falsify the record.

**Not changed, and deliberately.** Phrases naming the group rather than the model — *the $\mathrm{SU}(4)$ action*, *the $\mathrm{SU}(4)$ rules*, *an $\mathrm{SU}(4)$-only article*, *the $\mathrm{SU}(4)$ phase*, *the $\mathrm{SU}(4)$-breaking value* — stay as they are: they refer to $\mathrm{SU}(4)$ itself, and the model keeps that group.

## 7. Verification

* Spectrum, mass matrix and kernel recomputed on the fifteen traceless Hermitian generators; $9$ zeros, six $32v^{2}$ modes, kernel dimension $9$.
* Real bracket span of the six generators computed as $15$; the complex closure count $9$ is quoted from the owner article and distinguished in the new row.
* No site build was run and no git command changed the repository. The published files written in this pass are the eleven articles listed in §6 plus the introduction; the only internal files written are this audit, the vacuum-restructuring internal summary and the coupling note.
