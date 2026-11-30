# __The Mean-Field Action Above $M_{\mathrm{VR}}$: One Quarter, Two Invariants and the Effective Potential at Large $N$__

----> <a href="../articles_physics_simplified/the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The mean-field corner](mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html) states that its free energy is a function of two invariants and that the mean field is zero. **Which action does that corner evaluate, what does "large $N$" do to the potential, and what is the size of the correction it neglects?**

**The answer.**

$$
\boxed{\;\frac{V}{N}=\mu_{\Xi}u+\mu_{s}w+\bigl(\lambda_{1}+\lambda_{2}\bigr)u^{2}+\lambda_{3}uw+\lambda_{4}w^{2},\qquad u\equiv\frac{\operatorname{tr}\bar\Xi^{2}}{N},\quad w\equiv\frac{\bigl(\operatorname{tr}\bar\Xi\bigr)^{2}}{N^{2}},\qquad \frac{1}{N}=\frac14.\;}
$$

**Three things happen to the potential at large $N$, and each is a statement about traces.** The four quartics collapse to three combinations; **$\lambda_{1}$ and $\lambda_{2}$ become indistinguishable**; and sixteen components become two variables. **The neglected correction is $1/N=25\%$**, which is the corner's one quarter and the reason the corner is a corner.

**The article's thesis.** The mean-field action is the tree action **plus** one trace-log, **and the trace-log is not where the simplification is**: the simplification is in the traces, which at leading order factorise. **So the corner's content is a statement about multi-trace factorisation and not about loops**, and a reader who expects the "mean field" to be an approximation to the dynamics will be surprised.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, sixteen real scalars. **$N=4$ is the number of colours and it is fixed**; large $N$ is a device for organising the trace algebra, and its corrections are evaluated at $N=4$ and not extrapolated.

**Position.** First article of this category: this one writes the action at large $N$, [the gap equation](the-mean-field-gap-equation-above-m-c-a-trivial-saddle-by-symmetry-and-two-self-energies-at-order-one-over-n.html) solves it, and [the fluid](the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill.html) reads the result thermodynamically.

## The Action the Corner Evaluates

**The tree action for the scalar sector, and the two ways to write its quartics.**

$$
V=\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}+\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}.
$$

**At finite $N$ the four quartics are four independent invariants**: $\operatorname{tr}\Xi^{4}$ is not a function of $\operatorname{tr}\Xi^{2}$, and the difference between them is what distinguishes $\lambda_{1}$ from $\lambda_{2}$.

**The mean-field action is this one plus the trace-log of the fluctuations.**

$$
\Gamma[\bar\Xi]=S_{\mathrm{cl}}[\bar\Xi]+\frac{N}{2}\operatorname{tr}\ln\Bigl(\frac{\delta^{2}S}{\delta\Xi\,\delta\Xi}\Big[\bar\Xi\Big]\Bigr),
$$

**with $N$ counting the colours in the trace and the factor $\tfrac12$ the usual one for a bosonic loop.** The first term is the tree action and the second is one loop; **the mean-field approximation is the neglect of two loops and beyond**, which is a statement about powers of $1/N$ and not about powers of the quantum of action.

**So "mean field" is a large-$N$ truncation and not a weak-coupling one**, and the two are different: the coupling can be large while the trace-log's corrections are small, because the correction is $1/N$ and the colour sum is what makes it so.

**The objection.** *A trace-log with no small coupling is not an approximation.* **It is an approximation in $1/N$, and that is the corner's claim**: the two-loop terms carry $1/N^{2}$, and at $N=4$ that is $6.25\%$ against the one-loop's $25\%$. **The corner's error is therefore $25\%$ against the tree, or $6\%$ against itself**, and both numbers come from $N=4$.

## What Large $N$ Does to the Traces

**The factorisation, stated as the one identity that does the work.**

$$
\frac{\operatorname{tr}\Xi^{4}}{N^{2}}=\Bigl(\frac{\operatorname{tr}\Xi^{2}}{N}\Bigr)^{2}\Bigl(1+O\bigl(1/N\bigr)\Bigr)
\qquad\text{when }\operatorname{tr}\Xi^{2}=O(N).
$$

**The identity is the standard multi-trace factorisation**: at large $N$ a single-trace operator's expectation factorises into products of lower ones, **and the reason is that a trace over $N$ lines is a sum of $N$ terms whose cross-terms are $1/N$ suppressed.**

**Applied to the four quartics, it gives the article's main formula in three lines.**

$$
\frac{V}{N}=\mu_{\Xi}u+\mu_{s}w+\bigl(\lambda_{1}+\lambda_{2}\bigr)u^{2}+\lambda_{3}uw+\lambda_{4}w^{2}+O\bigl(1/N\bigr),
\qquad
u=\frac{\operatorname{tr}\bar\Xi^{2}}{N},\quad w=\frac{\bigl(\operatorname{tr}\bar\Xi\bigr)^{2}}{N^{2}}.
$$

**Four quartics became three combinations and the count is the content.**

| finite-$N$ invariant | coefficient | large-$N$ image | what happened |
|---|---|---|---|
| $\operatorname{tr}\Xi^{4}$ | $\lambda_{1}$ | $u^{2}$ | merged with $\operatorname{tr}\Xi^{2}$'s square |
| $(\operatorname{tr}\Xi^{2})^{2}$ | $\lambda_{2}$ | $u^{2}$ | merged with the above |
| $(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ | $\lambda_{3}$ | $uw$ | survives as a product |
| $(\operatorname{tr}\Xi)^{4}$ | $\lambda_{4}$ | $w^{2}$ | survives as a square |

**$\lambda_{1}$ and $\lambda_{2}$ are therefore one number at leading order**, and the combination is their sum. **That is a real degeneracy and it is the price of the approximation**: at finite $N$ the two are distinguishable, and the difference is a $1/N$ effect.

**The rescaling is the corner's unstated convention, and it is worth one paragraph.** In the box the double-trace couplings are read at their 't Hooft values: $\mu_{s}$, $\lambda_{2}$, $\lambda_{3}$, $\lambda_{4}$ rescaled by one, one, two and three powers of $N$ so that each term of $V/N$ is $O(1)$ when $u$ and $w$ are, for a trace direction of order $N$. **With the couplings left fixed the double-trace terms would grow with $N$ and the two-variable story would be a different model** — so "the quartics organise by their scaling" is a convention about couplings and not a symmetry, and the corpus's corner states it in one sentence and trusts the reader to supply the powers.

**Sixteen components become two variables.** The effective potential is a function on the $(u,w)$ plane, so the mean-field action's scalar sector is a two-dimensional problem; **the corner's "two invariants" is exactly this, and it is a statement about the leading order in $1/N$ and not about the theory.**

## One Quarter, and What It Measures

**The number, and its two readings.**

$$
\frac{1}{N}=\frac14=25\%,\qquad \frac{1}{N^{2}}=6.25\%\quad\text{at }N=4.
$$

**The first is the one-loop's size against the tree and the second is the two-loop's against the one-loop**, and both are large enough to matter: **a $25\%$ correction is a corner and not an expansion's first term.**

**The comparison the corpus makes is with $N=3$**, where the corresponding numbers are $33\%$ and $11\%$: **the primordial model's $N$ is larger and its corner is therefore better**, and that is the one quantitative advantage the above-$M_{\mathrm{VR}}$ mean field has over its lower-$N$ counterparts.

**What the quarter is not.** It is not an error bar on a prediction — **nothing here is compared with data** — and it is not a coupling: it is the dimension of the colour trace's inverse. **A reader who reads $25\%$ as an uncertainty has read it as the wrong kind of number**; it is the size of the term the corner drops.

**The honest sentence.** The mean-field corner is good to about a quarter, and the quarter is a property of the gauge group's rank and not of the regime. **That is unusually clean for a corner**, and it is why [the corner article](mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html) leads with the number.

## The Mean Field Is Zero, and That Is the Action's Statement

**The saddle, from the formula above, is one line.**

$$
\frac{\partial}{\partial u}\Bigl(\frac{V}{N}\Bigr)=\mu_{\Xi}+2\bigl(\lambda_{1}+\lambda_{2}\bigr)u+\lambda_{3}w=0,
\qquad
\frac{\partial}{\partial w}\Bigl(\frac{V}{N}\Bigr)=\mu_{s}+\lambda_{3}u+2\lambda_{4}w=0,
$$

**so with $\mu_{\Xi}>0$ and $\mu_{s}>0$ the only solution of the linear system is $u=w=0$**, which is $\bar\Xi=0$. **The mean field is zero because the phase is symmetric**, and the saddle's triviality is the phase's and not the approximation's.

**What would make it nonzero.** A negative $\mu_{\Xi}$ turns the first equation's solution positive and the saddle moves to the condensate — **which is [the restructuring](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html)'s event and the boundary of this category.** Above $M_{\mathrm{VR}}$ the quadratic coefficient is positive and the saddle sits at the origin.

**The consequence for the trace-log is the article's last structural point.** With $\bar\Xi=0$ the fluctuation operator is the free one, so the trace-log is a free-field determinant and its contribution is the zero-point sum — **which the corpus does not compute.** So the mean-field action at the symmetric saddle is the tree action plus a constant the corpus leaves open, **and that is why this category's content is the trace algebra and not the loop integral.**

**The objection.** *A mean field that is zero has no mean field content.* **It has the content of a saddle-point expansion about a symmetric point**: the fluctuations are physical, their spectrum is the tree spectrum plus $1/N$ corrections, and the corrections are the next article's subject. **A trivial saddle is not a trivial expansion.**

## Checks

1. $u=\operatorname{tr}\bar\Xi^{2}/N$ and $w=(\operatorname{tr}\bar\Xi)^{2}/N^{2}$ are $O(1)$ when the eigenvalues are $O(\sqrt N)$.
2. $\operatorname{tr}\Xi^{4}/N^{2}=(u)^{2}(1+O(1/N))$ for $\Xi$ of order $\sqrt N$, so $\lambda_{1}$ and $\lambda_{2}$ merge into $\lambda_{1}+\lambda_{2}$.
3. $\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}/N=\lambda_{3}N^{2}uw$ and $\lambda_{4}(\operatorname{tr}\Xi)^{4}/N=\lambda_{4}N^{3}w^{2}$: both survive, and both need $N$-suppressed couplings to stay $O(1)$.
4. Four finite-$N$ quartics give three large-$N$ combinations and two variables.
5. $1/N=25\%$ and $1/N^{2}=6.25\%$ at $N=4$; at $N=3$ they are $33\%$ and $11\%$.
6. The saddle equations are linear in $(u,w)$ and give $u=w=0$ for $\mu_{\Xi},\mu_{s}>0$.
7. At $\bar\Xi=0$ the fluctuation operator is free, so the trace-log is the zero-point sum, which the corpus does not compute.
8. The trace-log carries $N$ and the two-loop terms $N^{0}$, so the expansion parameter is $1/N$.

## Summary

**The mean-field action is the tree action plus one trace-log at large $N$**, and its simplification is not the loop but the traces: **at leading order $\operatorname{tr}\Xi^{4}$ factorises into $(\operatorname{tr}\Xi^{2})^{2}/N$**, so the four quartics become three combinations and $\lambda_{1}$ merges with $\lambda_{2}$.

**Sixteen components become two variables**, the invariants $u$ and $w$, and the effective potential is a function on that plane — which is what the corner's "two invariants" means and what its "mean field is zero" then follows from, since $\mu_{\Xi}>0$ puts the saddle at the origin.

**The neglected correction is $1/N=25\%$**, and it measures the truncation's size and not an uncertainty: **the corner is good to about a quarter, and the quarter is the colour trace's inverse.**

## Summary of Notation

| symbol | meaning |
|---|---|
| $N$ | the number of colours, $4$; the trace runs over it |
| $u$, $w$ | the two invariants $\operatorname{tr}\bar\Xi^{2}/N$ and $(\operatorname{tr}\bar\Xi)^{2}/N^{2}$ |
| $\Gamma[\bar\Xi]$ | the effective action: tree plus one trace-log |
| $1/N$ | the mean-field parameter, $25\%$ at $N=4$ |
| saddle | the stationary point of $V/N$ in $(u,w)$; the origin above $M_{\mathrm{VR}}$ |
| multi-trace factorisation | $\operatorname{tr}\Xi^{4}/N^{2}\to u^{2}$, the identity the corner rests on |

## Further Reading

- [Mean Field Above $M_{\mathrm{VR}}$](mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html). The corner and its refusals.
- [The Mean-Field Gap Equation Above $M_{\mathrm{VR}}$](the-mean-field-gap-equation-above-m-c-a-trivial-saddle-by-symmetry-and-two-self-energies-at-order-one-over-n.html). The saddle solved and the fluctuations.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The finite-$N$ invariants the corner merges.
- [The One-Loop Effective Potential](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html). The trace-log's content, computed.
- [The Restructuring of the Primordial Model](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html). Where the saddle leaves the origin.
