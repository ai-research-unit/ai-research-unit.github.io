# __Which Terms Survive, and What Invariance Cannot Decide: A Linear Condition and the Coefficients It Leaves Open (simplified)__

----> <a href="../articles_physics/which-terms-survive-and-what-invariance-cannot-decide-a-linear-condition-and-the-coefficients-it-leaves-open.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Once a carrier is accepted and a pairing is chosen the candidate terms are fixed, and the subset that survives is fixed by invariance alone — a term is admitted exactly when its variation under every generator of the group vanishes, $\delta_{\alpha}T=0$ — so admissibility is a computation and not a preference, while invariance is a filter that fixes the shape of the admitted space and never the point inside it, leaving every coefficient forced by the basis, fixed by a requirement outside invariance, or declared.

## The Load-Bearing Ideas

### 1. The condition is linear, so the admitted terms are a kernel

Let $T$ be a candidate and $\tilde g(\alpha)$ a one-parameter family in the group with generator $\tau_{\alpha}$; the infinitesimal action on $T$ is a derivation and the condition is $\delta_{\alpha}T=0$ for every $\alpha$ — a term is admitted when its variation under every generator vanishes and rejected when one generator's variation is nonzero. The test is linear in $T$, which is why it runs term by term and why a sum of admitted terms is admitted: the variations span a subspace $V$, the admitted terms are those annihilated by all of $V$ — the kernel of $T\mapsto(\delta_{\alpha}T)_{\alpha}$ — and the practical question "which terms may I write" becomes "what is the kernel of this finite matrix of linear conditions", whose rank is the obstruction and is computable. Invariance is the right condition because a local transformation is a redundancy and not a change: a density that moved under it would make the action depend on the description, and stationarity would select a representative rather than a field.

### 2. The candidate space is finite at each degree, and the group enters twice

A candidate is built from the field and its derivatives in the carrier's tensor algebra, the pairing (the trace for a matrix-valued field, the scalar part or Hermitian form for an element), and the group's invariants, which choose the contraction. The group enters first in the candidate space — $d_{abc}$ exists for $\mathrm{SU}(3)$ and $\mathrm{SU}(4)$ and vanishes for $\mathrm{SU}(2)$, so $\operatorname{tr}F^{3}$ is a candidate for one group and not another with no change to the carrier — and then in the condition, since the transformation law tested is the group's; a group therefore decides both which terms are put to the test and which pass. Candidates are graded by dimension $d=k+p\,\delta$ ($k$ derivatives, $p$ fields, $\delta$ the field's dimension), and at each dimension there are finitely many contractions, so the list can be written and closed. Two terms differing by a total derivative are one term, since the action of a total divergence is a boundary term and does not vary and the corpus drops boundary terms — which is why the $\theta$-term survives as a term and does nothing classically.

### 3. Four verdicts, with the standard examples

Admitted. The curvature's square $-\frac12\operatorname{tr}\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}$ is invariant because the trace is cyclic; the Dirac pair $\bar\Xi(i\mathbf{g}_{\imath}D_{\imath}-m)\Xi$ is invariant because $\bar\Xi$ carries the conjugate representation and the two factors' transformations cancel — both admitted at unit or at a constant local multiplier, the distinction being Helmholtz's. Not admitted. A mass term for a connection, $m^{2}\sum_{a}\sum_{\imath}A_{a,\imath}A_{a,\imath}$, fails because the inhomogeneous part of $A\mapsto\tilde gA\tilde g^{-1}+\tilde g\,\partial\tilde g^{-1}$ makes the variation nonzero — "the gluon is therefore massless by what the action permits and not because its mass happens to be small". Admitted only after a change of the field's status. The same mass term becomes admissible when the symmetry is broken or the field shifted: the Stueckelberg shift $A_{\imath}\mapsto A_{\imath}-\frac1g\partial_{\imath}\vartheta$ restores a symmetry the mass term alone destroys, and the Higgs insertion gives the mass through a scalar's expectation — the verdict is not reversed, the candidate is changed. Admitted and inert. The $\theta$-term $\theta\sum F\tilde F$ is invariant, since $\tilde F$ transforms as $F$ does and the contraction is a singlet, and it is a total derivative, so it has no classical effect — a fourth class, the one that makes "allowed" and "doing something" distinct.

### 4. What the filter cannot reach

Four things, each handed to another article: the overall coefficient (invariance is linear, so if $T$ is admitted so is $cT$ for any $c$ — the scale comes from normalisation or measurement); the sign ($T$ and $-T$ are both admitted, and the sign is fixed by positivity, a Euclidean statement); the choice among admitted terms of different content (when several invariants survive at one dimension, invariance admits all and selects none — exactly the $\mathrm{SU}(4)$ potential); and whether an action exists at all (that is Helmholtz's question, asked of the equation and not of the term). The boundary stated once: invariance is a filter on a space of candidates and not a generator of that space — it can say no, it cannot say "and there is nothing else"; the space is the carrier's and the pairing's, the filter is the group's.

### 5. Every coefficient has one of three sources

| source | example | how it is known |
|---|---|---|
| the basis | $\frac12$ in the element form, $\frac14$ in the component form | forced by $\operatorname{tr}(t_{a}t_{b})=\frac12\delta_{ab}$ |
| a requirement outside invariance | the overall sign | fixed by positivity, a Euclidean statement |
| a declaration | the fifth quartic set to zero; the relative size of the symmetric quartic | chosen, and to be labelled as chosen |

The first is arithmetic and can be checked — a basis whose arrays carry two different trace norms forces a rescaling per array, and the $\frac12$ and $\frac14$ follow from the normalisation and nothing else, so a coefficient from this source is not a choice and reporting it as one under-claims. The second is a requirement and can be argued: the sign of the curvature's square is not free once the density is to have one sign, and the printed sign and the Hermiticity type are one statement. The third is a declaration and cannot be derived; it is the residue, and it is where honest labelling matters.

The primordial potential is the corpus's own case. The $\mathrm{SU}(4)$ scalar is the whole matrix and the trace the only contraction, so keeping it "adds one quadratic, two cubics and three quartics"; the potential writes four of the five quartics and sets the last to zero — $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ needs an odd power of the matrix, and the sector uses $\Xi$ only through $\Xi^{2}$ and $\operatorname{tr}\Xi$. The corpus's sentence does three things worth imitating: it names the omitted term, it gives the reason (the odd power is not built from the objects the rest of the potential uses), and it classifies the omission as a declaration while denying it the status of a symmetry. The classification is not pedantry: reported as invariance, the omission would suggest a different potential is impossible, whereas it is possible and simply not written — and a declaration is only visible against a count, which is why the closure article comes first.

### 6. The sign and the normalisation, and the two ways a number can be wrong

$T$ and $-T$ are both invariant, so the sign has a source outside the filter: in this corpus positivity — the Hamiltonian bounded below, or $e^{-S_{E}}$ convergent on the Euclidean section — so the sign is a statement about energy and not about symmetry, and a density copied without its convention line is not a weaker claim but an ambiguous one. The relative sign of kinetic and potential terms is what makes the potential's minimum a vacuum rather than a maximum, so one requirement fixes two signs at two places. A normalisation forced by the basis is not a choice; a normalisation copied across bases is an error — $\operatorname{tr}(t_{a}t_{b})=\frac12\delta_{ab}$ gives $\frac12$ in the element form and $\frac14$ in the component form, and a basis with the fourteen arrays at norm two and the corner at twelve forces a per-array rescaling with a factor of six between the families, so a coefficient carried from one form to the other without the basis change is off by the trace norm, invisibly. And the second failure mode is a count presented as a normalisation: a display listing the three frame directions and the sum as four items has sixteen arrays and fifteen generators, and no normalisation can repair a count — a normalisation moves numbers, not the number of objects.

The rule, four clauses: a forced coefficient is reported as forced with the basis statement that forces it; a coefficient fixed by a requirement is reported with the requirement and not with the word "natural"; a declared coefficient is reported as declared together with the count that shows it is a choice ("four of five", "one of two"); and no coefficient is reported with no source at all. The rule is not stylistic: the corpus's claims must be separable into what follows from the algebra, what follows from a requirement, and what is chosen, and a coefficient with no source breaks the separation so that a reader cannot tell whether a disagreement with observation is a failure of the framework or of a convention — the labelling is what makes the corpus falsifiable where it is a physics claim.

## What the Article Does Not Claim

- It does not say declarations are bad: a corpus must declare, since the alternative is a Lagrangian of free parameters and no predictions; declaring is how a finite potential is stated, and four-of-five is a legitimate choice.
- It does not say invariance is weak: its output is a space and not a point, and a filter that leaves a five-dimensional space of quartics has excluded every non-invariant quartic, which is the whole of what it promises.
- It does not reopen the carrier, the acceptance or the admissibility questions; it is about the residue they leave.
- It does not supply scale, sign or selection, and says so: the algebra supplies the basis that forces two coefficients and the sectors that type every term, and no reason to prefer one admitted invariant to another.

## Five-Sentence Summary

1. A candidate term is admitted exactly when its variation under every group generator vanishes, a linear condition whose kernel is the admitted subspace and whose rank is the obstruction.
2. Candidates are finite at each dimension, are graded by $d=k+p\delta$ and identified modulo total derivatives, and the group enters both in building them (through $d_{abc}$, say) and in testing them.
3. The verdicts are four: admitted (the curvature square, the Dirac pair), not admitted (the connection mass term), admitted after the field's status changes (Stueckelberg, Higgs), and admitted but inert (the $\theta$-term).
4. Invariance cannot fix the overall coefficient, the sign, the choice among surviving invariants, or whether an action exists — it is a filter on a space and not a generator of it.
5. Every coefficient is therefore forced by the basis, fixed by a requirement such as positivity, or declared — and the primordial potential's four-of-five quartics, with $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ omitted, is the model of declaring honestly against a count.

## One-Sentence Version

Invariance is a linear condition that admits exactly the terms whose variation vanishes and leaves behind a space rather than a point, so every coefficient in a density is either forced by the basis, fixed by a requirement outside invariance, or declared — and a corpus that does not label the third claims more than it has.

## What This Simplification Omits

- The pair of sector sentences quoted in the introduction, the inheritance from the hub and the closure article, the full statement of what the algebra supplies in its table, the summary of notation, the summary, and the further reading.

Kept: the condition with its kernel and rank reading and its redundancy justification; the candidate space with the three ingredients, the double entry of the group, the grading, the total-derivative identification and the $\theta$-term remark; all four verdicts with their formulas and quotations; the four things the filter cannot reach and the boundary statement; the three-source table with all three arguments, the primordial count of one quadratic, two cubics, three quartics and four-of-five written, the three things the honest sentence does, the sign and positivity discussion, both normalisation failure modes with the factor six and the sixteen-versus-fifteen count, and all four clauses of the rule; and all four disclaimers.
