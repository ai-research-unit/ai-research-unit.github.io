# __Audit: The Sextet Mass Normalisation, Option A Executed__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **A corpus-wide convention change, executed 2026-11-25 on the user's instruction ("A").** Eleven files, twenty-nine edits, build clean.

## What Was Wrong

**The corpus stated three things that cannot all hold.** With $Ξ_0=v_CD$, $D=\operatorname{diag}(-3,1,1,1)$, $\operatorname{tr}D^{2}=12$, an orthonormal basis $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$, and the canonical mass term $\tfrac12M^{2}A^{2}$:

$$
\operatorname{tr}\bigl([t_a,\Xi_0]^{\dagger}[t_b,\Xi_0]\bigr)=8\,g_4^{2}v_C^{2}\,\delta_{ab}\ \text{on the six}
\ \Longrightarrow\ M_X^{2}=16\,g_4^{2}v_C^{2}.
$$

**The corpus wrote $\tfrac12g_4^{2}v_C^{2}$**, a factor $32$ low, and reconciled it with the array-level $32v^{2}$ by defining $v_C=8v/g_4$. **That $8$ was $\sqrt{2\cdot32}$**, a bookkeeping square root with no derivation: it was chosen so the chain closed.

**The $16$ is derived and the $8$ was not.** $16=(\Delta d)^{2}=(1-(-3))^{2}$ is one power of the commutator on each side of the trace; the $2$ that turns $16$ into $32$ is the $\tfrac12$ of $\tfrac12M^{2}A^{2}$. **Both factors are statements about the Lagrangian**, so $v_C=\sqrt2\,v/g_4$ follows rather than being fitted.

## What Changed

| file | edits | what |
| --- | --- | --- |
| `the-breaking-…-six-leptoquarks.md` | 7 | the display, the conversion, the $\sqrt{2\cdot32}$ sentence, three table rows, the notation row |
| `six-leptoquarks-above-m-c-…` | 6 | two displays, the checks row, the **Mass.** sentence, the notation row ($g_4v_C/\sqrt2\to4g_4v_C$) |
| `lepton-flavour-…` | 3 | the contact-term identity, two table rows |
| `matching-at-m-c-…` | 4 | three table rows, one prose display |
| `the-mass-matrix-of-the-fifteen-…` | 1 | the notation row defining $v_C$ |
| `the-one-coupling-…` | 2 | display and notation row |
| `the-primordial-coupling-…` | 1 | display, and the "up to the corpus's normalisation" hedge removed |
| `the-threshold-scales-…` | 1 | checks row |
| `three-diagrams-…` | 2 | prose and notation row |
| `the-lagrangian-and-the-scalar-matrix-…` | 1 | "with the corpus's normalisation" replaced by the explicit basis |
| `the-lagrangian-and-the-sixteen-…` | 8 | $v_C$ formula, numeric, the check display, three table rows, two prose numbers |

**Unchanged everywhere: $32v^{2}$.** The array condensate $v$ does not move; only the relation between $v_C$ and $v$ does.

## The Numbers

| quantity | before | after |
| --- | --- | --- |
| $M_X^{2}$ | $\tfrac12g_4^{2}v_C^{2}$ | $16g_4^{2}v_C^{2}$ |
| $v_C$ | $8v/g_4=3.85\times10^{5}$ GeV | $\sqrt2\,v/g_4=6.82\times10^{4}$ GeV |
| $v_C$ in prose | $385$ TeV | $68$ TeV |
| $M_X$ in terms of $v_C$ | $g_4v_C/\sqrt2$ | $4g_4v_C$ |
| $M_X$ | $2.33\times10^{5}$ GeV | unchanged |
| the inverse check | $\tfrac12(0.730)(3.853\times10^{5})^{2}=5.42\times10^{10}$ | $16(0.730)(6.818\times10^{4})^{2}=5.43\times10^{10}$ |

**The inverse check was recomputed, not relabelled**: the same $5.43\times10^{10}$ GeV$^{2}$ comes back, whose root is the coupling article's $2.33\times10^{5}$ GeV.

## The One Physical Consequence, Stated

**The four-fermion coefficient's elegance is lost.** The old $\tfrac12$ made

$$
\frac{g_4^{2}}{2M_X^{2}}=\frac{1}{v_C^{2}}
$$

exactly, which is the reason the corpus chose it: the coupling cancels and $v_C$ alone sets the contact-term scale. **Under $M_X^{2}=16g_4^{2}v_C^{2}$ the identity becomes**

$$
\frac{g_4^{2}}{2M_X^{2}}=\frac{1}{32\,v_C^{2}}=\frac{1}{2(\Delta d)^{2}v_C^{2}} .
$$

**The physical point survives**: the coupling still cancels, and the condensate is still the only scale. **What changes is the coefficient**, from $1$ to $1/32$, and it is now traceable to $(\Delta d)^{2}$ rather than to a chosen normalisation. `lepton-flavour-…` was updated to say this.

**A reader who wants the old elegance back must choose option C**, $\Xi_0=\frac{v_C}{4\sqrt2}D$, which restores $1/v_C^{2}$ at the cost of a $4\sqrt2$ nobody can read off the vacuum. **That trade was put to the user and A was chosen.**

## Verified

| check | outcome |
| --- | --- |
| Gram eigenvalue, machine | $8$ six times, nine zeros |
| $16g_4^{2}v_C^{2}=32v^2$ | holds at $v_C=\sqrt2v/g_4$, machine-checked |
| $4g_4v_C=M_X$ | $4(0.8544)(6.82\times10^{4})=2.33\times10^{5}$ |
| residual `\tfrac12 g_4 v_C` forms | zero |
| residual $385$ TeV / $8v/g_4$ | zero |
| brace parity, inline-dollar parity, display-dollar parity, eleven files | all balanced |
| tables | two pre-existing pipe-in-math flags, present identically at `HEAD`, not introduced here |
| build | exit $0$, eleven targets written, sitemap $3358$ urls |

## Not Changed, and Why

- **`the-weak-sector-…`** uses $v_C=10v$ as an explicit illustrative choice for an expansion in $v/v_C$, and says so. It is not a claim about the condensate.
- **`M_X^{2}/M_{W_R}^{2}=2g_4^{2}/g_R^{2}`** is a ratio of two masses and is independent of the normalisation of $v_C$.
- **The $250$ TeV floor against $M_X=233$ TeV** in `matching-at-m-c-…` is a pre-existing tension between two different estimates, not created here, and not touched.

## Addendum, same day: The Yukawa Ledger

**A second inconsistency, found while answering a question and patched.** *The Lagrangian and the Primordial Model* wrote the Yukawa as $y\,\bar\xi\,Ξ_{15}\,\xi+y'\,\bar\xi\,Ξ_{1}\,\xi$ and then said "the model sets $y'$ to zero", while *The Lagrangian and the Sixteen* wrote $y_{\alpha\beta}\bar\xi^{\alpha}Ξ\xi^{\beta}$ with no split at all. **Expanded, the second article's form has $y'=y_{\alpha\beta}$, not zero**: two statements about one coefficient.

**Resolved by the first option the user chose: drop $y'$ everywhere.** One matrix $y_{\alpha\beta}$ on the copy index, which is what both articles now write.

**The trace channel is kept as an explanation and not as a term.** The article now shows the split $Ξ=Ξ_{15}+Ξ_{1}$ with $Ξ_{15}=Ξ-\tfrac14(\operatorname{tr}Ξ)\mathbb1$, states that each channel is an independent invariant, and gives the reason the second is not written: **$\operatorname{tr}\Xi_0=v_C\operatorname{tr}D=0$, so the trace channel is the zero matrix at the vacuum** and no mass, mixing or mass relation can depend on a coefficient multiplying it. What it would change is the coupling of $\delta\operatorname{tr}\Xi$ to a fermion pair, which nothing in the corpus uses.

**Verified:** the split identity and $Ξ_1(v_CD)=0$ by machine; one site in the whole corpus carried $y'$ and it is now gone; brace, dollar and table checks clean; build exit $0$.
