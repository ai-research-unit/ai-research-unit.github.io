# __The Mean-Field Action Above $M_{\mathrm{VR}}$: One Quarter, Two Invariants and the Effective Potential at Large $N$ (simplified)__

----> <a href="../articles_physics/the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The mean-field action is the tree action plus one trace-log, and the simplification is not in the trace-log but in the traces, which at leading order factorise — so the corner's content is a statement about multi-trace factorisation and not about loops, and the correction it neglects is $1/N=1/4=25\%$, which is the corner's one quarter.

$$
\frac{V}{N}=\mu_{\Xi}u+\mu_s w+\bigl(\lambda_1+\lambda_2\bigr)u^2+\lambda_3uw+\lambda_4w^2,\qquad u\equiv\frac{\operatorname{tr}\bar\Xi^2}{N},\quad w\equiv\frac{\bigl(\operatorname{tr}\bar\Xi\bigr)^2}{N^2},\qquad \frac{1}{N}=\frac14
$$

## The Load-Bearing Ideas

### 1. The action the corner evaluates

$$
V=\mu_{\Xi}\operatorname{tr}\Xi^2+\mu_s\bigl(\operatorname{tr}\Xi\bigr)^2+\lambda_1\operatorname{tr}\Xi^4+\lambda_2\bigl(\operatorname{tr}\Xi^2\bigr)^2+\lambda_3\bigl(\operatorname{tr}\Xi\bigr)^2\operatorname{tr}\Xi^2+\lambda_4\bigl(\operatorname{tr}\Xi\bigr)^4,
$$

and at finite $N$ (the number of colours) the four quartics are four independent invariants: $\operatorname{tr}\Xi^4$ is not a function of $\operatorname{tr}\Xi^2$, and the difference between them is what distinguishes $\lambda_1$ from $\lambda_2$.

$$
\Gamma[\bar\Xi]=S_{\mathrm{cl}}[\bar\Xi]+\frac{N}{2}\operatorname{tr}\ln\Bigl(\frac{\delta^2S}{\delta\Xi\,\delta\Xi}\Bigl[\bar\Xi\Bigr]\Bigr),
$$

where the first term is the tree action and the second one loop, with $\bar\Xi$ the mean field and the factor $\tfrac12$ the usual one for a bosonic loop — so the mean-field approximation is the neglect of two loops and beyond, a statement about powers of $1/N$ and not about powers of the quantum of action. "Mean field" is therefore a large-$N$ truncation and not a weak-coupling one: the coupling can be large while the trace-log's corrections are small, because the correction is $1/N$ and the colour sum is what makes it so. The objection that a trace-log with no small coupling is not an approximation is answered by the approximation being in $1/N$: the two-loop terms carry $1/N^2$, which at $N=4$ is $6.25\%$ against the one-loop's $25\%$ — so the corner's error is $25\%$ against the tree, or $6\%$ against itself, and both numbers come from $N=4$.

### 2. What large $N$ does to the traces

$$
\frac{\operatorname{tr}\Xi^4}{N^2}=\Bigl(\frac{\operatorname{tr}\Xi^2}{N}\Bigr)^2\Bigl(1+O\bigl(1/N\bigr)\Bigr)\qquad\text{when }\operatorname{tr}\Xi^2=O(N),
$$

the standard multi-trace factorisation: at large $N$ a single-trace operator's expectation factorises into products of lower ones, because a trace over $N$ lines is a sum of $N$ terms whose cross-terms are $1/N$ suppressed.

| finite-$N$ invariant | coefficient | large-$N$ image | what happened |
|---|---|---|---|
| $\operatorname{tr}\Xi^4$ | $\lambda_1$ | $u^2$ | merged with $\operatorname{tr}\Xi^2$'s square |
| $(\operatorname{tr}\Xi^2)^2$ | $\lambda_2$ | $u^2$ | merged with the above |
| $(\operatorname{tr}\Xi)^2\operatorname{tr}\Xi^2$ | $\lambda_3$ | $uw$ | survives as a product |
| $(\operatorname{tr}\Xi)^4$ | $\lambda_4$ | $w^2$ | survives as a square |

Four quartics become three combinations, and the count is the content: $\lambda_1$ and $\lambda_2$ are one number at leading order, the combination being their sum — a real degeneracy and the price of the approximation, since at finite $N$ the two are distinguishable and the difference is a $1/N$ effect.

The rescaling is the corner's unstated convention: the double-trace couplings are read at their 't Hooft values, $\mu_s$, $\lambda_2$, $\lambda_3$, $\lambda_4$ rescaled by one, one, two and three powers of $N$ so that each term of $V/N$ is $O(1)$ when $u$ and $w$ are, for a trace direction of order $N$ — with the couplings left fixed the double-trace terms would grow with $N$ and the two-variable story would be a different model, so "the quartics organise by their scaling" is a convention about couplings and not a symmetry. And sixteen components become two variables: the effective potential is a function on the $(u,w)$ plane, so the scalar sector is a two-dimensional problem — a statement about the leading order in $1/N$ and not about the theory.

### 3. One quarter, and what it measures

$$
\frac{1}{N}=\frac14=25\%,\qquad \frac{1}{N^2}=6.25\%\quad\text{at }N=4,
$$

the first the one-loop's size against the tree and the second the two-loop's against the one-loop, both large enough to matter: a $25\%$ correction is a corner and not an expansion's first term. Compared with $N=3$, where the numbers are $33\%$ and $11\%$, the primordial model's $N$ is larger and its corner therefore better — the one quantitative advantage the above-$M_{\mathrm{VR}}$ mean field has over lower-$N$ counterparts.

The quarter is not an error bar on a prediction — nothing here is compared with data — and it is not a coupling: it is the inverse of the dimension of the colour trace, so a reader who reads $25\%$ as an uncertainty has read it as the wrong kind of number; it is the size of the term the corner drops. The honest sentence: the mean-field corner is good to about a quarter, and the quarter is a property of the gauge group's rank and not of the regime.

### 4. The mean field is zero, and that is the action's statement

$$
\frac{\partial}{\partial u}\Bigl(\frac{V}{N}\Bigr)=\mu_{\Xi}+2\bigl(\lambda_1+\lambda_2\bigr)u+\lambda_3w=0,\qquad \frac{\partial}{\partial w}\Bigl(\frac{V}{N}\Bigr)=\mu_s+\lambda_3u+2\lambda_4w=0,
$$

so with $\mu_{\Xi}>0$ and $\mu_s>0$ the only solution of the linear system is $u=w=0$, which is $\bar\Xi=0$: the mean field is zero because the phase is symmetric, and the saddle's triviality is the phase's and not the approximation's. A negative $\mu_{\Xi}$ turns the first equation's solution positive and moves the saddle to the condensate — the restructuring's event and this category's boundary; above $M_{\mathrm{VR}}$ the quadratic coefficient is positive and the saddle sits at the origin.

The consequence for the trace-log is the last structural point: with $\bar\Xi=0$ the fluctuation operator is the free one, so the trace-log is a free-field determinant and its contribution is the zero-point sum, which the corpus does not compute — so the mean-field action at the symmetric saddle is the tree action plus a constant the corpus leaves open, which is why this category's content is the trace algebra and not the loop integral. The objection that a zero mean field has no mean-field content is answered by its having the content of a saddle-point expansion about a symmetric point: the fluctuations are physical, their spectrum is the tree spectrum plus $1/N$ corrections — a trivial saddle is not a trivial expansion.

## Five-Sentence Summary

1. The mean-field action is the tree action plus one trace-log, so the approximation is a truncation in $1/N$ rather than in the coupling.
2. At large $N$ the trace $\operatorname{tr}\Xi^4$ factorises into the square of $\operatorname{tr}\Xi^2$, collapsing four quartics to three combinations and making $\lambda_1$ and $\lambda_2$ indistinguishable.
3. Sixteen components reduce to the two invariants $u$ and $w$, which is a statement about leading order in $1/N$ and not about the theory.
4. The neglected correction is $1/N=25\%$, with the two-loop term $6.25\%$ at $N=4$, and $33\%$ and $11\%$ at $N=3$.
5. With positive quadratic coefficients the saddle is $u=w=0$, the mean field is zero because the phase is symmetric, and the trace-log reduces to an uncomputed zero-point constant.

## One-Sentence Version

At large $N$ the four scalar quartics collapse to three combinations in two invariants, the saddle of the resulting potential sits at zero because the phase is symmetric, and the whole corner costs a $25\%$ correction at $N=4$.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the boxed potential with $u$, $w$ and $1/N$; the full tree potential; the $\Gamma$ display; the large-$N$ versus weak-coupling distinction; $25\%$ and $6.25\%$; the factorisation identity; the four-row invariant table; the $\lambda_1+\lambda_2$ degeneracy; the 't Hooft rescaling convention; the two-variable reduction; the $N=3$ comparison; the not-an-error-bar and not-a-coupling statements; both saddle equations; the restructuring boundary; the free determinant and the uncomputed zero-point sum; and the trivial-saddle objection.
