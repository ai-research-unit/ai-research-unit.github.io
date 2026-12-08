# __The Closure of the Term List: Dimension, Locality and the Count That Ends the Search (simplified)__

----> <a href="../articles_physics/the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The list of terms in a density closes because locality bounds the derivative count, dimension bounds the total degree, and the carrier bounds the available contractions — so at each dimension the number of ways to contract is finite and the search for terms ends by counting, which is what makes "the only dimension-four invariant" a conclusion and not a boast.

## The Load-Bearing Ideas

### 1. The three bounds

Locality: the density at a point depends on the fields and finitely many of their derivatives — without it a term could carry any number of derivatives and the list would not close. Dimension: with the speed one and the action carrying no dimension, a derivative has dimension one, a vector field one, a scalar one, a fermion $\frac32$, and the density must have dimension four, so a term's dimension is

$$
d=k+\sum_i p_i\,\delta_i
$$

($k$ the derivative count, $p_i$ the number of fields of type $i$, $\delta_i$ their dimensions) — and since $d=4$ with every $\delta_i>0$, the number of fields is bounded above, and with it the number of derivatives; that is the closure, and it is arithmetic. Contractions: at a given dimension and field content the ways to contract are finite because the carrier's invariant tensors are finitely many — the trace, the scalar part, the Hermitian form, $\varepsilon_{\imath\jmath\kappa\lambda}$ and the generators' symmetric and antisymmetric invariant tensors are the whole list used here. Locality bounds the derivatives, dimension bounds the fields, the carrier bounds the contractions.

### 2. The count for the whole density

With one connection, one fermion and one scalar the dimension-four candidates are these and no others:

| candidate | dimension | admitted? | note |
|---|---|---|---|
| $\operatorname{tr}\sum F_{\imath\jmath}F_{\imath\jmath}$ | $4$ | yes | the gauge kinetic term |
| $\bar\Xi\gamma_{\imath}D_{\imath}\Xi$ | $4$ | yes | the fermion kinetic term |
| $\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$ | $4$ | yes | the scalar kinetic term |
| $(\operatorname{tr}\Xi^{2})^{2}$ and the other quartics | $4$ | yes | all admitted, none selected — the residue |
| $\bar\Xi\,\Xi\,\Xi$ (Yukawa) | $4$ | yes | with the scalar insertion |
| $\sum\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda}$ | $4$ | yes, and inert | a total derivative |
| $m^{2}\sum A_{\imath}A_{\imath}$ | $4$ | no | the gauge mass fails invariance |
| $\operatorname{tr}F^{3}$ | $6$ | out of range at $d=4$ | excluded by dimension here; at $d=6$ the group decides — $d_{abc}=0$ for $\mathrm{SU}(2)$ only |
| $\bar\Xi\sum\varepsilon_{\imath}\varepsilon_{\jmath}\sigma_{\imath\jmath}F_{\imath\jmath}\Xi$ | $5$ | out of range | the Pauli term; non-renormalisable |
| $(\bar\Xi\Xi)^{2}$ | $6$ | out of range | a four-fermion term |

Read the table as three verdicts per row — there is such a term, it is invariant or not, its dimension is admissible or not: the first is the count's, the second the filter's, the third the closure's, and a row can fail any of the three for a different reason. That is why sentences about excluded terms should say which of the three they use: the $F^{3}$ exclusion is dimensional and the gauge-mass exclusion is invariance, two different arguments — and the $d_{abc}$ question is a third, not idle, because at dimension four it does not arise while at dimension six it decides $\operatorname{tr}F^{3}$ by group. The table is short because the field content is short: add a second scalar and $\Xi_{1}^{\dagger}\Xi_{2}$ appears, add a second fermion and a mixing Yukawa appears — the claim is not that the list is short in general but that it is finite for a given content.

### 3. Three things the count does not close

Lower-dimension terms are not excluded by dimension, only by symmetry: a scalar mass $\operatorname{tr}\Xi^{2}$ has dimension two, a fermion mass $\bar\Xi\Xi$ and a cubic $\operatorname{tr}\Xi^{2}\operatorname{tr}\Xi$ dimension three; a dimension-four count forbids dimension five and above and never claimed more. Whether they appear is decided by the symmetry the corpus imposes — the primordial potential writes two cubics precisely because no $\Xi\mapsto-\Xi$ symmetry is imposed on that matrix, so a potential "with only quartics" is one with a discrete symmetry, and the symmetry is a choice.

The topological term is admitted, dimension-four and inert: $\varepsilon\operatorname{tr}FF$ is the one further invariant at dimension four, its integral is quantised, and its coefficient is a free parameter — the primordial article calls $\theta_{4}$ "a free parameter of the Lagrangian and not a function of the group". The count finds it and invariance admits it; nothing in either excludes it, its coefficient is the residue, and its physical status is a separate question.

And the count is silent about terms built from objects the corpus has not introduced: a dual curvature, a second connection, a torsion — each is dimension-four or not, and none is in the table because the object is not in the theory. The closure is relative to the field content, and the field content is the corpus's choice — weaker than "nothing else can be written" and stronger than "these are the terms we happen to use".

### 4. Why the count is what ends the search

A filter without a finite domain is not a procedure: the invariance test is linear and computable, but "computable over what" has to be answered first, and the count answers it — so the filter runs to completion and the short list is a result rather than an impression. That is the ordering of the two filters: the count and the carrier fix the domain, invariance selects inside it, and neither substitutes for the other — a count without invariance gives every admissible-dimension contraction, invariance without a count has nothing finite to run on. The corpus's one action per force is the composition of the two, which is why four sectors with four groups arrive at the same short list: the domain is the same and the selection is the same. And the honest ceiling: the count proves finiteness and not uniqueness — several admitted terms of the same dimension remain, and their coefficients are declared, which is why the title says "the count that ends the search" and not "the count that fixes the answer".

## What the Article Does Not Claim

- It does not claim the list is short in general, only finite for a given field content.
- It does not exclude lower-dimension terms: dimension forbids five and above, and symmetry decides the rest.
- It does not exclude the topological term, which is admitted, inert, and carries a free coefficient.
- It does not claim closure against objects the corpus has not introduced; the closure is relative to the field content, which is a choice.
- It does not prove uniqueness, only finiteness; the residue is declared in the next article's subject.

## Five-Sentence Summary

1. Locality bounds the derivative count, dimension bounds the total field content through $d=k+\sum_i p_i\delta_i=4$, and the carrier bounds the contractions, so the candidate space at dimension four is finite.
2. For one connection, one fermion and one scalar the candidates are the curvature square, the two kinetic terms, the quartics, the Yukawa and the topological density, with the gauge mass failing invariance and $F^{3}$, the Pauli term and the four-fermion term failing dimension.
3. Each row fails for one of three different reasons — no such term, not invariant, out of range — and the corpus should name which, since the $F^{3}$ exclusion is dimensional at dimension four while the gauge-mass exclusion is invariance.
4. Lower-dimension terms are excluded by symmetry and not by dimension (which is why two cubics are written), the topological term is admitted and inert with a free coefficient, and the closure is relative to the field content.
5. The count makes the invariance filter runnable and their composition gives the shared short list, but it proves finiteness and not uniqueness.

## One-Sentence Version

Locality, dimension and the carrier's finite set of invariant tensors close the term list at each dimension, so the invariance filter runs over a finite domain and the short list of admitted terms is a result — finite, but not unique.

## What This Simplification Omits

- The comparison with the hub's curvature-only count, the summary of notation, the summary, and the further reading.

Kept: all three bounds with the dimension formula, the field dimensions and the tensor list; the full ten-row candidate table with three-verdict reading, the $F^{3}$ and gauge-mass distinction, the $d_{abc}$ remark and the field-content caveat; all three exceptions with the dimension-two and dimension-three examples, the $\Xi\mapsto-\Xi$ remark, the quantised topological integral and $\theta_{4}$, and the silent-objects caveat with its two-sided formulation; the ordering argument, the one-action composition and the finiteness-not-uniqueness ceiling; and all five disclaimers.
