# __Asymptotic But Not Convergent: Why $\alpha_s/\pi$ Is a Weight and Not a Remainder__

----> <a href="../articles_physics_simplified/asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The corner.** Corner 1 again, the classical limit, coordinate $\varepsilon_{\mathrm{cls}}\to0$. The previous article priced the move:
$\alpha_s/\pi=3.75\times10^{-2}$. This one asks what kind of a number that price is, and the answer is that it is a
weight and never a remainder.

**The term it deletes.** The same residue, $-b_0g_s^3/(16\pi^2)$ in front of $\tfrac14G^a_{\mu\nu}G^a_{\mu\nu}$, and
the tower of higher corrections behind it: the $\mathcal O(\alpha_s^n)$ pieces of the coefficient, which are what a
truncation leaves out. The corner deletes all of them at once. The question is what the deletion costs, and the cost
is not a bound.

**The number it prints.** The truncation stops improving at an order of about $1/\alpha_s\approx8.5$, where the terms
are of order $e^{-1/\alpha_s}\approx2\times10^{-4}$. So the corner's first neglected term is of size $2\times10^{-4}$
and the next one is larger.

**What it refuses.** It refuses an error bar. It refuses the instruction "take one more order and be safe", because
one more order is worse. And it refuses to identify the smallest term with the instanton, which is the corner 6
article's business and a different exponential by nineteen orders.

**The answer.**

$$
\boxed{\;n_*\approx\frac{1}{\alpha_s}=\frac{1}{0.1179}=8.5,
\qquad |t_{n_*}|\approx e^{-1/\alpha_s}=e^{-8.48}=2.1\times10^{-4},
\qquad \text{and } |t_{n_*+1}|>|t_{n_*}|\;}
$$

**Standing.** The series in question is the perturbative expansion of any QCD coefficient; the growth rate is set by
$b_0=11-\tfrac23N_f$; the comparison is QED's, where the same mechanism gives an optimal order of $1/\alpha=137$ and
a smallest term of order $e^{-137}=10^{-60}$.

## Origin of the Model

**Two kinds of series.** A convergent series has terms that fall faster than any power and a remainder bounded by the
first omitted term. An asymptotic series has terms that fall, reach a minimum, and then grow without bound; its
remainder is bounded by the first omitted term only for the order at which the terms are decreasing, and the bound
degrades as more terms are added. Perturbation theory in a renormalisable field theory produces the second kind. This
is not a defect of the calculation; it is a theorem about the number of diagrams.

**Why the number of diagrams grows factorially.** The $n$-loop coefficient is a sum over a number of diagrams that
grows like $n!$ for large $n$, and each diagram contributes a comparable amount after renormalisation. A sum of $n!$
terms of a common size is $n!$ times that size, so the coefficient $c_n$ grows like $n!$ and the series
$\sum_n c_n\alpha_s^n$ has a finite radius of zero: it diverges for every nonzero coupling.

**What fixes the growth rate.** The rate is not arbitrary. It is set by the same coefficient that sets the running,
$b_0$, so that $c_n\sim n!(b_0/2\pi)^n$ up to a factor per order. That is why the optimal truncation order is a
function of $\alpha_s$ and $b_0$ and of nothing else in the density, and why this corner's number and corner 6's
number are two readings of one coefficient.

**The weight and the remainder.** A weight is a number that multiplies a term and is used as given: $\alpha_s/\pi$
multiplies the one-loop coefficient and the product is the correction. A remainder is a bound on what was left out.
The corner has the first and not the second, and the whole article is the distinction. A calculation that quotes
$3.75\times10^{-2}$ and attaches "plus or minus that much" has misread a weight as a remainder.

**What the classical limit therefore is.** It is not the first term of a convergent expansion whose later terms are
smaller. It is the largest term of a divergent expansion, or one of the largest, and the truncation is a choice of
where to stop rather than a consequence of the terms becoming negligible.

## The One-Loop Coefficient

**The coefficient's two jobs.** $b_0$ fixes the running, which is the previous article's subject, and it fixes the
growth rate of the series, which is this one's. The two jobs are one number read at two places, and the second is the
one that decides whether a truncation has an error bar.

**The smallest term, computed.** With $\alpha_s(M_Z)=0.1179$ the truncation order is
$n_*\approx1/\alpha_s=1/0.1179=8.48$, and the size of the term there is
$e^{-1/\alpha_s}=e^{-8.48}=2.07\times10^{-4}$. The refined estimate replaces the numerator by $2\pi/b_0$, which at
five flavours is $2\pi/7=0.90$, giving $n_*=7.6$. The corpus quotes $8.5$; the two agree to the precision of the
statement, which is a statement of order.

**The growth after the minimum.** The ratio of consecutive terms at order $n$ is $(n+1)b_0\alpha_s/2\pi$. At
$n=8$ and five flavours that ratio is $9\times7\times0.1179/6.283=1.18$, so the ninth term is eighteen per cent larger
than the eighth and the tenth is larger again. Past the minimum the series diverges, and the divergence is fast.

**The best possible accuracy.** The smallest term is the best accuracy any truncation of this series can reach, and it
is $2\times10^{-4}$ at the $Z$ pole. That is a per-mille-level ceiling on perturbative QCD at that scale, and it is
the reason precision determinations quote a theory error and not only a scale-variation error.

**Where the ceiling moves.** At $\alpha_s=0.2672$, the one-loop value at $6.54\times10^{-20}$, the order is $1/0.2672=3.7$ and the
smallest term is $e^{-3.74}=2.4\times10^{-2}$. The ceiling has moved from per mille to two per cent in one decade of
running, and below $3.27\times10^{-20}$ it is of order one. The corner's accuracy is a function of the coupling, and the coupling is
a function of the scale.

## The Regulator and the Subtraction

**Where the factorial comes from, in one image.** A chain of $n$ nested loops in a single region produces $n!$
orderings of the loop momenta, and the renormalon is the name for the configuration where the chain is soft. The
Borel transform of the series converts $n!$ into a pole, and the pole's position is $2\pi/b_0$ in the Borel variable.

**The ambiguity, computed.** A pole on the positive axis makes the Borel integral ambiguous, and the ambiguity is
the residue times $e^{-2\pi/b_0\alpha_s}$. At five flavours and the $Z$ pole,
$2\pi/(7\times0.1179)=7.6$, so the ambiguity is $e^{-7.6}=5\times10^{-4}$, of the same order as the smallest term. The
two estimates of the truncation error agree, which is the consistency that makes the statement credible.

**Why the regulator cannot remove it.** Dimensional regularisation removes the ultraviolet divergences and leaves the
renormalon, because the renormalon is an infrared configuration. A regulator that removed it would have to introduce
a scale at which the chain is cut, and that scale is $\Lambda$: the ambiguity is the same object as the
non-perturbative content, seen from the perturbative side.

**Scheme dependence, honestly.** The coefficients $c_n$ depend on the scheme from two loops onward, and so does the
minimum's precise position. The statement that the series is asymptotic, and that the optimal order is of order
$1/\alpha_s$, is scheme-independent; the value $8.5$ is $\overline{\mathrm{MS}}$'s. The article quotes one scheme and
says so, which is the discipline
[The Beta Function as the Residue of a Counterterm](../articles_physics/the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html)
states for the running and this article restates for the truncation.

## The Solutions

**The three regimes of one series.** Below the optimal order the terms fall: the ratio of successive terms is of order
$n b_0\alpha_s$, which at $n=1$ is $0.83$ and at $n=8$ is $6.6$. At the optimal order they stop falling, at
$n_*\approx8.5$ and of size $2\times10^{-4}$. Above it they grow, and the growth is fast: the term at order $n$ exceeds
the minimal one by about $\exp((n-n_*)^2/(2n_*))$, which at $n=17$ is $\exp(72.25/17)=\exp(4.25)=70$.

**What that means for a truncation.** A truncation at order $8$ is the best the series can do, and its error is
$2\times10^{-4}$ — but the error is not a bound, because the order-$9$ term is larger than the order-$8$ term, and the
order-$17$ term is seventy times larger still. A truncation at order $17$, chosen because someone wanted more accuracy,
is worse than the truncation at order $8$ by two orders of magnitude.

**The exact prefactors.** The corpus quotes the parametric forms $n_*\approx1/\alpha_s$ and
$|t_{n_*}|\approx e^{-1/\alpha_s}$. The exact coefficient of $1/\alpha_s$ carries $b_0$, the $2\pi$ of the loop measure
and the scheme, so the optimal order sits at $8.5$ times a factor of order one and the minimal term at $2\times10^{-4}$
times a factor of order one. Neither factor moves the exponential, and the exponential is the article's content.

## Neighbouring Objects

**The electromagnetic series.** The same mechanism with $\alpha=1/137$: the optimal order is $1/\alpha=137$ and the
minimal term is $e^{-137}=10^{-59.5}=3\times10^{-60}$. Against this corner's $2\times10^{-4}$ the ratio is
$e^{128.5}=10^{55.8}$, so the electromagnetic series is fifty-six orders more accurate at its best than this one is at
its best. That is the quantitative form of the phrase "the worst classical limit in the corpus".

**The convergent neighbours.** Not every small parameter in the corpus is asymptotic. The $\varepsilon$ expansion of
corner 4 is a truncation of a renormalisation-group flow and its terms are not factorial; the $1/N$ expansion of corner
5 is a counting whose terms are powers of $1/3$ with no factorial growth. Both are small parameters whose truncations
improve, and this corner is the one where improvement stops.

**The instanton, kept separate.** The minimal term $2\times10^{-4}$ is not the instanton's weight
$7\times10^{-24}$. The two differ by nineteen orders, they come from different mechanisms, and the corner 6 article
that pairs them is where the distinction is booked. Confusing them here would misplace this article's number by
nineteen orders, which is the error the corpus's exponent table exists to prevent.

## The Effective Theory

**The truncation as an effective theory.** Stopping at order $n_*$ is the same operation as integrating out the modes
the neglected terms would have described. The neglected terms are not wrong; they are the effect of configurations
the truncation does not resolve, and their size is the size of that effect.

**The comparison with QED, which is the point.** QED's series is asymptotic for the same reason, with the same
factorial growth. Its optimal order is $1/\alpha=137$ and its smallest term is $e^{-137}=10^{-60}$. No measurement in
the corpus reaches $10^{-60}$, so QED's asymptotic character is invisible and its perturbation series behaves as if it
converged. QCD's optimal order is $8.5$ and its smallest term is $2\times10^{-4}$, both within reach. The difference is
not a difference in the mechanism; it is the value $\alpha_s/\pi=3.75\times10^{-2}$ against
$\alpha/\pi=2.32\times10^{-3}$, the same sixteenfold the previous article printed.

**What this buys and what it costs.** It buys the right to quote a theory error as the smallest term, which is what
precision QCD does. It costs the right to improve indefinitely: an eight-loop calculation is the best this series
allows at the $Z$ pole, and a nine-loop one is worse. The four-loop and five-loop coefficients that exist are near the
optimum and are used as a check on the estimate, not as an improvement on it.

**The boundary the corner marks.** Below about $3.27\times10^{-20}$ the optimal order is below one, so the perturbative expansion
has no term that is smaller than the next. That is the precise statement of where corner 1 ends, and it is the reason
corner 6 exists: the strong-coupling corner is not a different approximation but the region where this one has no
usable order.

**What it refuses, finally.** It refuses the identification of the smallest term with the instanton weight. The
smallest term is $e^{-1/\alpha_s}\approx2\times10^{-4}$; the instanton weight is $e^{-2\pi/\alpha_s}=7\times10^{-24}$;
the ratio is $2.9\times10^{19}$. A truncation error and a tunnelling amplitude are different exponentials, and the
corner 6 article is where that distinction is priced.

## Checks

1. **The optimal order.** $1/\alpha_s=1/0.1179=8.48$; the corpus's $8.5$ is that number to two figures.
2. **The smallest term.** $e^{-8.48}=2.07\times10^{-4}$, and the corpus quotes $2\times10^{-4}$.
3. **The refined order.** $2\pi/(b_0\alpha_s)=6.283/(7\times0.1179)=7.61$, so the refined and quoted orders differ by
   $8.48/7.61=1.11$, eleven per cent.
4. **The growth past the minimum.** At $n=8$, $(n+1)b_0\alpha_s/2\pi=9\times0.8253/6.283=1.18$, so the ninth term is
   eighteen per cent larger than the eighth.
5. **The ceiling at $6.54\times10^{-20}$.** $1/0.2672=3.74$ and $e^{-3.74}=2.4\times10^{-2}$, so the best accuracy is two per
   cent against the $Z$ pole's per mille.
6. **QED's invisibility.** $e^{-137}=10^{-59.5}$, which is $10^{55}$ times smaller than QCD's smallest term at the
   $Z$ pole.

## Summary

Corner 1 deletes the quantum residue of $\tfrac14G^aG^a$ and with it the whole tower behind it, and the tower
does not converge. The coefficients grow factorially at a rate $b_0$ fixes, so the truncation stops improving at order
$1/\alpha_s=8.5$ with a smallest term $e^{-1/\alpha_s}=2\times10^{-4}$.

That number is a weight and not a remainder. It says what a loop costs, not what was left out, and the difference
matters because a remainder can be shrunk by taking more orders and a weight cannot. Past order eight at the $Z$ pole
the terms grow again, and the best accuracy available is per mille.

QED has the same mechanism with an optimal order of $137$ and a smallest term of $10^{-60}$, so its asymptotic
character is invisible. The sixteenfold in the coupling is what makes the difference visible here, and the corner's
refusal is sharp: no error bar, no more orders, and no identification with the instanton.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $n_*$ | the optimal truncation order, $1/\alpha_s\approx8.5$ |
| $c_n$ | the $n$-loop coefficient of the series |
| $b_0$ | the one-loop coefficient, $11-\tfrac23N_f$ |
| $e^{-1/\alpha_s}$ | the smallest term's size, $2\times10^{-4}$ |
| $e^{-2\pi/\alpha_s}$ | the instanton weight, $7\times10^{-24}$ |
| $\alpha_s/\pi$ | the loop weight, $3.75\times10^{-2}$ |
| $\overline{\mathrm{MS}}$ | the scheme in which $8.5$ is quoted |

## Further Reading

- [The Sixteenfold Weight](../articles_physics/the-sixteenfold-weight-alpha-s-over-pi-and-the-worst-classical-limit-in-the-corpus.html). The price of the same cut.
- [The One-Loop Coefficient of QCD](../articles_physics/the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient.html). $b_0$, which sets the growth rate.
- [The Second Coefficient](../articles_physics/the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). Scheme dependence from two loops.
- [The Beta Function as the Residue of a Counterterm](../articles_physics/the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). The scheme discipline this article inherits.
- [The Regulator and the Subtraction of QCD](../articles_physics/the-regulator-and-the-subtraction-of-qcd-the-lattice-the-slavnov-taylor-identity-and-the-gribov-question.html). The regulator that cannot remove the renormalon.
- [The Approximations of Quantum Chromodynamics](../articles_internal/approximation-Quantum-Chromodynamics.html). The plan, and the corner this article belongs to.
