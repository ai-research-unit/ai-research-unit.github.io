# __The Scalar's Two Indices: One Trace and the Count Sixteen (simplified)__

----> <a href="../articles_physics/the-scalars-two-indices-and-the-count-sixteen.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar $\Xi$ is a Hermitian $4\times4$ matrix with $4\times4=16$ real components, split as $\mathbf{4}\otimes\bar{\mathbf{4}}=\mathbf{15}\oplus\mathbf{1}$ — fifteen traceless, matching $\dim\mathrm{SU}(4)=15$ because the Hermitian matrices are $i\mathfrak{su}(4)$, and one trace — a structure forced by the existence of the mass operator and by nothing else.

## The Load-Bearing Ideas

### 1. The representation is read off the indices, and it is forced

$$
\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1,\qquad 15+1=16 .
$$

A $4\times4$ matrix carries one lower and one upper index, and the product is reducible: the $\mathbf1$ is the trace $\operatorname{tr}\Xi$ and the $\mathbf{15}$ is the traceless part, the adjoint. Both pieces are carried by the same field, and the reason the field is a matrix and not a vector is one line — the contraction $\bar\xi\Xi\xi$ is a singlet of $\bar{\mathbf4}\otimes\mathbf4$, and the singlet of that product is the matrix itself. Why this and not the $\mathbf4$: the mass operator decides it,

$$
\bar\xi\Xi\xi\to\mathbf1\quad\Longleftrightarrow\quad \bar{\mathbf4}\otimes\Xi\otimes\mathbf4\supset\mathbf1\quad\Longleftrightarrow\quad \Xi\in\bar{\mathbf4}\otimes\mathbf4,
$$

and $\mathbf4\otimes\mathbf4=\mathbf6\oplus\mathbf{10}$ contains no $\bar{\mathbf4}$ — the $\mathbf{10}$ symmetric and the $\mathbf6$ antisymmetric, $10+6=16$, neither of them the $\bar{\mathbf4}$ — so a scalar in the fundamental forms no mass operator with one $\bar\xi$ and one $\xi$. The scalar's index structure is not a choice; it is the existence of the Yukawa sector.

Three counts that must not be confused: sixteen real components is the field's degrees of freedom; sixteen complex entries of a general $4\times4$ is not this field, since Hermiticity halves $32$ to $16$; and fifteen is the traceless part, the generators. The middle one is the trap — a count of $32$ has forgotten the dagger, and any count larger has multiplied by an index no generator acts on.

### 2. Why Hermitian, three ways

- From the mass operator: writing the Yukawa as $X+y^*X^{\dagger}$ with $X=y\,\bar\xi\Xi\xi$, the conjugate term carries $\Xi^{\dagger}$ where the first carries $\Xi$, so the sum depends on the two only through $\tfrac12(\Xi+\Xi^{\dagger})$ and an anti-Hermitian part cancels between the halves — the field the fermions couple to is the Hermitian part, and an anti-Hermitian matrix would be a field with no Yukawa coupling and therefore no mass.
- From the potential: $\operatorname{tr}\Xi^2$ and $\operatorname{tr}\Xi^4$ are real only for Hermitian $\Xi$; for a general complex matrix the degree-two invariant is $\operatorname{tr}\Xi^{\dagger}\Xi$, not $\operatorname{tr}\Xi^2$, and every quartic would carry its own dagger — the corpus's potential is written in traces without daggers, which is a statement that the field is Hermitian.
- From the equations: varying a Hermitian $\Xi$ and varying $\Xi^{\dagger}$ give the same equation, not a conjugate pair, so the sixteen components give sixteen equations and not half of thirty-two — the third reason the same sixteen appears in every count of this field.

### 3. The two labels, and the index that is not on the scalar

A component carries a spatial row and a spatial column, both $1,\dots,4$, and the group acts on both by $\Xi\mapsto U\Xi U^{\dagger}$: two labels, both made local, and that is the whole list — not a copy, not a family, not a triplet–antitriplet pair beyond the two already named. No generator acts on a third index, and the reason is not that a third index would need a sixteenth generator — a $\mathrm{U}(1)$ on a new label would not enlarge $\mathrm{SU}(4)$ at all, and "fifteen is all the room there is" is a statement about one factor's dimension, not about how many factors a model may have. The reason is that the declaration names one factor.

And the copy index is the case that shows the choice is a ledger entry and not a theorem: the model does carry a two-valued label $\alpha=1,2$, not made local, and it sits on the fermion and on the Yukawa matrix, not on $\Xi$ — $\mathcal{L}_Y=y_{\alpha\beta}\,\bar\xi_{\alpha}^{\dagger}\Xi\xi_{\beta}$, with $\Xi$ a singlet under $\alpha$; a copy index on $\Xi$ would make the count sixty-four rather than sixteen, a different model with one scalar matrix per copy. Sixteen is the count of the declared field, and the declaration fixes it.

The pair of indices does double duty, and that is why the matrix is not extravagant: the same two indices give the representative–scalar vertex its commutator and the Yukawa operator its singlet, so the covariant derivative is a commutator and not a multiplication:

$$
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4[A_{\imath},\Xi],
$$

the bracket forced by the two-index structure rather than assumed — one structure, two jobs, and sixteen is the smallest count that does both.

### 4. The count, twice, and the two tables agree

| bookkeeping | count |
|---|---|
| diagonal entries, real | $4$ |
| off-diagonal entries, one complex pair per unordered pair | $6\times2=12$ |
| total | $\mathbf{16}$ |

| block | real |
|---|---|
| the trace $\mathbf1$ | $1$ |
| the traceless $\mathbf{15}$ | $15$ |
| total | $\mathbf{16}$ |

Six pairs above the diagonal give twelve real, plus four real diagonal entries: sixteen — no component double-counted and none missing, and the agreement of the two tables is the check. Degrees of freedom and components are the same number here: a real scalar has one degree of freedom per component, unlike a fermion, so sixteen components are sixteen degrees of freedom before any eating.

### 5. What the counting does not fix, and the one thing it does

The representation leaves four things open: the potential — two quadratics and four quartics with six free coefficients, the traceless pair and the trace's own quadratic and two quartics, the representation fixing how many terms there are and not what they are, and being silent on signs; the mass, $\mu^2$ being a parameter, so whether the origin is a minimum is a statement about its sign and not about the count; the vacuum's shape, since any traceless diagonal form is available to a Hermitian matrix and the count does not choose; and the Yukawa matrix, whose entries are free, the representation fixing only that the operator exists.

What the counting does fix, stated positively: one Goldstone boson per broken generator and no more, so the count that matters is a ceiling — sixteen components can feed up to twelve generators, and twelve is the most any traceless vacuum in this field can break, since every traceless Hermitian matrix is conjugate to a diagonal one and four distinct eigenvalues leave $\mathrm{U}(1)^3$, so $15-3=12$. Whatever shape the potential chooses, the multiplet is large enough to feed it, and a smaller multiplet might not have been.

The six is the potential's number and not the representation's: for the declared vacuum the stabiliser is nine-dimensional and the count is $15-9=6$, with ten components surviving the eating. A reader who carries $6$ away from this article should carry the vacuum with it — the representation supplies the ceiling, twelve, the vacuum supplies the actual count, six, and reading the second as a consequence of the counting is the one mistake to avoid.

## Five-Sentence Summary

1. A Hermitian $4\times4$ scalar has sixteen real components, fifteen traceless ones matching $\dim\mathrm{SU}(4)$ and one trace, which is the decomposition $\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1$.
2. The matrix structure is forced: a singlet mass operator $\bar\xi\Xi\xi$ requires $\Xi\in\bar{\mathbf4}\otimes\mathbf4$, and $\mathbf4\otimes\mathbf4=\mathbf6\oplus\mathbf{10}$ has no $\bar{\mathbf4}$, so a fundamental scalar could form no mass.
3. Hermiticity is forced three ways — only the Hermitian part survives $X+X^{\dagger}$ in the Yukawa, the potential's dagger-free traces are real only then, and the sixteen components give sixteen equations rather than half of thirty-two.
4. The two indices, row and column, are both local and are the whole list; the copy index sits on the fermion and the Yukawa matrix and not on $\Xi$, which would make sixty-four, and the same two indices make the covariant derivative a commutator.
5. The counting fixes no potential coefficient, no mass sign, no vacuum shape and no Yukawa entry, but it fixes the ceiling of twelve broken generators against the declared vacuum's six, with ten components surviving.

## One-Sentence Version

The scalar's sixteen real components are the fifteen of the algebra plus one trace, forced by the mass operator and by Hermiticity, with two local indices and no third, a ceiling of twelve broken generators, and every coefficient left free.

## What This Simplification Omits

- The introduction's pointers to the potential and Lagrangian articles, the checks table of twelve rows, the summary, and the notation table and further reading.

Kept: the decomposition and the mass-operator forcing with $\mathbf6\oplus\mathbf{10}$; the three-counts warning; all three Hermiticity arguments; both labels with the factor-counting clarification and the copy-index counterfactual of sixty-four; the commutator covariant derivative; both count tables; all four unfixed items; and the twelve-against-six ceiling distinction.
