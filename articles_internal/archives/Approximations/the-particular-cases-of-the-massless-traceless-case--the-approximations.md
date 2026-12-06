# The Approximations of the Massless-Traceless Case (archived sections)

Moved out of *The Particular Cases of the Massless-Traceless Case* when that article was confined to cases.

---

## The Approximations, Each With Its Bar

| approximation | statement | its error |
| --- | --- | --- |
| one loop | $V_{\text{eff}}=V_{0}+V_{1}$ | $O(\lambda^{2}/16\pi^{2})$ relative, a few per cent at $\alpha_{4}=0.058$ |
| leading log | keep $A\ln(\phi^{2}/\mu^{2})$, treat $B$ as a constant | $O(1/\ln)$ when the logarithm is large; the case states the logarithm's size |
| small quartics | $f/A$ as the expansion parameter of the rule | $O(f/A)$ in the direction comparison |
| near-boundary | $\lambda_{2}\to\tfrac{7}{12}\lvert\lambda_{1}\rvert$ with $\lambda_{1}<0$ | the flat manifold is exact at the boundary and its lifting is one-loop |
| large amplitude | $\phi^{2}\gg\mu_{s}$ | the trace's contribution is $O(\mu_{s}^{2}/\phi^{4})$ |
| the trace integrated out | $s=O(\lambda_{3}\phi^{2}/\mu_{s})$ | $O(\lambda_{3}^{2}\phi^{4}/\mu_{s}^{2})$ at dimension six |

**The rule for reading the table.** None of these bars is the deletion's. The deletion is exact; the
approximations are the computation's, and the article that uses one of them states its bar where it is used.

**The one bar that is not small.** If the quartics are of order one, the one-loop expansion's parameter is
$1/16\pi^{2}$ times an order-one number, and the leading-log treatment is a truncation rather than an
approximation. The case's numbers are only as good as the quartics are small, and the corpus's declared values
are small.

---

## Each Approximation's Bar, Quantified

**The four approximations and their sizes.** The case's results all carry one of four error bars, and the
article's job is to attach the right one.

| approximation | small parameter | its size at the corpus's values |
| --- | --- | --- |
| one loop | $\lambda_{i}/16\pi^{2}$ | $10^{-2}$ for $\lambda\sim1$, $10^{-4}$ for $\lambda\sim0.1$ |
| leading log | $1/\lvert\ln(\phi_{*}/\mu)\rvert$ | $1/(2/\lambda)$ — large only when $\lambda$ is small |
| large $\mu_{s}$ | $\lambda\phi^{2}/\mu_{s}$ | $10^{-2}$ if $\mu_{s}\sim100\phi^{2}$ |
| direction independence of $B$ | $\Delta B/\Delta A$ | $\sim1$ — this one is *not* small |

**Why the fourth is different.** The first three are controlled by a coupling or a ratio and shrink when the
corpus's parameters are chosen sensibly. The fourth is a ratio of two numbers of the same order — the finite part
and the coefficient — and it does not shrink. So a computation that keeps $A$ and drops $B$ is not making a
controlled approximation; it is making an uncontrolled one whose error is of order unity in the exponent. The
honest statement is the one the effective-theory article makes: the direction rule needs $B$, and $B$ is
scheme-dependent, so the direction's selection has a scheme-dependent piece at the order where $A$ and $B$
compete.

**The bars' bookkeeping.** Each article in the category declares which of the four it uses. The origin and the
fields articles use none — they are exact statements about the Lagrangian. The solutions article uses the tree
approximation and declares it. The coefficient article is one-loop exact and leading-log approximate. The
effective-theory article uses all four and is the only one that has to. That distribution is the category's
answer to "how accurate is this", and it is more informative than a single number would be.
