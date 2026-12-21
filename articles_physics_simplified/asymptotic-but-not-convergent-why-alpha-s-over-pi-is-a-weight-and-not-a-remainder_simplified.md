# __Asymptotic But Not Convergent: Why $\alpha_s/\pi$ Is a Weight and Not a Remainder__ (simplified)

----> <a href="../articles_physics/asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Corner 1, coordinate $\varepsilon_{\mathrm{cls}}$, deletes the whole tower of quantum corrections behind $-b_0g_s^3/16\pi^2$ in front of $\tfrac14G_{a}G_{a}$, and that tower does not converge. The coefficients grow factorially at a rate $b_0$ fixes, so the truncation stops improving at order $1/\alpha_s=8.5$ with a smallest term $e^{-1/\alpha_s}=2\times10^{-4}$. That number is a weight, not a remainder: it says what a loop costs, not what was left out.

$$
\boxed{\;n_*\approx\frac{1}{\alpha_s}=\frac{1}{0.1179}=8.5,
\qquad |t_{n_*}|\approx e^{-1/\alpha_s}=e^{-8.48}=2.1\times10^{-4},
\qquad |t_{n_*+1}|>|t_{n_*}|\;}
$$

## The Corner in Brief

| item | answer |
|---|---|
| corner | 1, the classical limit |
| coordinate | $\varepsilon_{\mathrm{cls}}\to0$ |
| term deleted | the $\mathcal O(\alpha_s^n)$ tower behind the curvature-square residue |
| number printed | $n_*=8.5$ and $e^{-1/\alpha_s}=2\times10^{-4}$ |
| refused | an error bar, the instruction to add orders, the instanton identification |

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. Two kinds of series
A convergent series has a remainder bounded by the first omitted term. An asymptotic series has terms that fall, reach a minimum, and then grow. Perturbation theory produces the second kind, and this is a theorem about the number of diagrams, not a defect of anybody's arithmetic.

### 2. Why the coefficients grow factorially
The $n$-loop coefficient is a sum over a number of diagrams that grows like $n!$, each contributing a comparable amount. A sum of $n!$ comparable terms is $n!$ times one term, so the series has radius zero.

### 3. The growth rate is $b_0$
The rate is not arbitrary: $c_n\sim n!(b_0/2\pi)^n$, with the same $b_0=11-\tfrac23N_f$ that sets the running. This corner's number and corner 6's number are two readings of one coefficient.

### 4. The smallest term, computed
$n_*=1/0.1179=8.48$, and $e^{-8.48}=2.07\times10^{-4}$. The refined estimate replaces the numerator by $2\pi/b_0=6.283/7=0.90$ and gives $7.6$; the two agree to the precision of an order-of-magnitude statement. Past the minimum, the ratio of consecutive terms at $n=8$ is $9\times0.8253/6.283=1.18$, so the ninth term is eighteen per cent larger than the eighth.

### 5. The best accuracy is the smallest term
Per mille at the $Z$ pole, two per cent at $6.54\times10^{-20}$ where $1/0.2672=3.74$ and $e^{-3.74}=2.4\times10^{-2}$, order one below $3.27\times10^{-20}$. The ceiling is a function of the coupling and therefore of the scale.

### 6. Where the factorial comes from
A chain of nested loops produces $n!$ orderings of the loop momenta; the renormalon is the soft configuration of that chain. Its Borel transform has a pole at $2\pi/b_0$, and the pole's residue times $e^{-2\pi/b_0\alpha_s}=e^{-7.6}=5\times10^{-4}$ is the Borel ambiguity, of the same order as the smallest term.

### 7. QED's invisibility, which is the point
The mechanism is identical and the numbers are not. QED's optimal order is $1/\alpha_u=861$ and its smallest term is $e^{-861}=10^{-374}$, so no measurement reaches it and the series behaves as if it converged. The sixteenfold in the coupling is the whole difference.

### 8. What the corner refuses
An error bar. The instruction to take one more order, since one more order is worse. And the identification of the smallest term with the instanton: $e^{-1/\alpha_s}=2\times10^{-4}$ against $e^{-2\pi/\alpha_s}=7\times10^{-24}$ is a factor $2.9\times10^{19}$.

### 9. Where the corner ends
Below about $3.27\times10^{-20}$ the optimal order falls below one, so no term is smaller than its successor. That is the precise boundary of corner 1, and it is why corner 6 is not a rival approximation but the region where this one has no usable order.

### 10. Where the series turns
Below the optimal order the terms fall, and the ratio of successive terms is of order $nb_0\alpha_s$: $0.83$ at $n=1$
and $6.6$ at $n=8$. At $n_*\approx8.5$ they stop falling, at a size of $2\times10^{-4}$, and above it they grow. A
truncation at order $17$ is worse than one at order $8$ by two orders of magnitude.

### 11. The neighbours that do converge
Not every small parameter here is asymptotic. The $\varepsilon_{\mathrm{ad}}$ expansion of corner 4 truncates a renormalisation-group
flow and the $1/N$ expansion of corner 5 counts powers of $1/3$; neither has factorial growth. This corner is the one
where more orders stop helping.

## What the Article Does Not Claim

- It does not claim perturbation theory is useless; at the $Z$ pole it is good to per mille, which is most measurements.
- It does not claim the divergence is a cancellation failure; it is a factorial growth of genuine contributions.
- It does not claim $8.5$ is exact; it is a counting at order, in $\overline{\mathrm{MS}}$, at one stated scale.
- It does not claim the Borel ambiguity and the smallest term are the same number; they are the same order, computed two ways.

## Five-Sentence Summary

1. The tower the classical limit deletes diverges factorially, at a rate set by $b_0$.
2. Truncation stops improving at order $1/\alpha_s=8.5$, with a smallest term of $2\times10^{-4}$.
3. That smallest term is the best accuracy the series allows at the $Z$ pole, and it is a weight rather than a bound.
4. Past the minimum the terms grow, so adding orders makes the answer worse and the error unbounded.
5. QED has the same mechanism with an optimal order of $861$, which is why its asymptotic character is invisible and QCD's is not.

## One-Sentence Version

The QCD perturbation series is asymptotic with optimal order $1/\alpha_s=8.5$ and smallest term $e^{-1/\alpha_s}=2\times10^{-4}$, so the loop weight is a price and not a bound, and the corner's accuracy is capped at per mille at the $Z$ pole.

## What This Simplification Omits

- The full derivation of the factorial growth, the Borel-plane discussion, the scheme-dependence paragraph, the effective-theory reading of the truncation, the six-item checks, the notation table and the further reading.

Kept: the two kinds of series; the factorial growth and its rate; the computed minimum; the Borel ambiguity; the QED comparison; the boundary where the corner ends; and the three refusals.
