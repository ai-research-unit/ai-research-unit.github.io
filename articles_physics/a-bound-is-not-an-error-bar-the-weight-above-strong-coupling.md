# __A Bound Is Not an Error Bar: The Weight at $1/\alpha_4\to0$__

----> <a href="../articles_physics_simplified/a-bound-is-not-an-error-bar-the-weight-above-strong-coupling_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The phase has one coupling and reads it twice. Once it is a loop expansion, and the reading is a
remainder, $\alpha_4/\pi=1.85\%$. Once it is an instanton sum, and the reading is a weight,
$e^{-2\pi/\alpha_4}=9.0\times10^{-48}$. The two numbers come from the same $\alpha_4$, one page apart. Are they two
estimates of the same thing, and if not, what does each one estimate?

**The claim.** They answer different questions and are not interchangeable. A remainder answers *how large is the
next term* of a series that has been truncated; it is an error bar, and it exists only while the series is being
improved. A bound answers *how large can this whole sector be*; it is an upper limit, it exists even where no series
does, and it is not symmetric. The phase's loop gives the first at order $1/\alpha_4=17$, where the smallest term is
about $2\times10^{-8}$. The phase's instanton sum gives the second, thirty-nine orders below that smallest term. At
the corner's endpoint $1/\alpha_4\to0$ the series is gone and the bound, now trivial, is all that is left.

**The answer.**

$$
\boxed{\;\underbrace{\frac{\alpha_4}{\pi}=1.85\%}_{n_*\approx1/\alpha_4=17,\ \ |t_{n_*}|\approx2\times10^{-8}}
\qquad\text{against}\qquad
\underbrace{e^{-2\pi/\alpha_4}=9.0\times10^{-48}}_{39\ \text{orders below }|t_{n_*}|}\;}
$$

**What this article is not.** It is not the QCD article's account of why perturbation theory is asymptotic. That
argument — factorial growth of diagrams, $b_0$ setting the growth rate, optimal truncation at $1/\alpha$ — is assumed
here and not repeated. It is not a computation of the instanton determinant, and it does not claim the weight is the
only nonperturbative effect. It is the phase's arithmetic at its own coupling, and a separation of two instruments
that the corpus holds on one number.

**Standing.** Eleven rows, seven vertex types, ten constants. The only constant with a value is $\alpha_4$, and its
value is the imported one: $0.0581$ at $M_X$, $0.0135$ at $M_P$, so $1/\alpha_4$ runs from $17.2$ to $74.2$.
Everything numeric below is a function of that single import. $b_0=34/3$ is computed from the content; the weight's
exponent is $2\pi/\alpha_4=8\pi^2/g_4^2$, which is the same imported number in another dress. The phase's other nine
constants have no values, and no statement in this article uses one.

## One Coupling, Two Readings

The two readings are both functions of $\alpha_4$ and both are exponentials or powers of it, which is why they are
easy to confuse. They are not the same function and they are not read at the same order.

| reading | the object | the formula | what it measures | at $M_X$ |
|---|---|---|---|---|
| loop | the first omitted term | $\alpha_4/\pi$ | distance from the truncation to the next term | $1.85\%$ |
| series minimum | the best the loop can do | $e^{-1/\alpha_4}$ | the size of the smallest term | $2\times10^{-8}$ |
| instanton | the whole tunnelling sector | $e^{-2\pi/\alpha_4}$ | an upper limit on nonperturbative effects | $9.0\times10^{-48}$ |

The second row is not a third instrument: it is the first instrument's floor. The remainder $\alpha_4/\pi$ is the
size of the next term *at the order one is working*; $e^{-1/\alpha_4}$ is the size of the term at the order where the
series stops improving. Both belong to the loop. The third row is a different kind of statement entirely.

**Why the middle row matters.** A remainder quoted without its floor invites the reader to improve the calculation
indefinitely. The phase's floor is at order $17$, and it is low: adding a eighteenth-order term makes the answer
worse, because the terms grow after the minimum. That is a statement about the phase's own coupling, and its small
size is the reason the loop is trustworthy here.

## The Remainder and Where It Stops Improving

The phase's series stops improving at an order set by $1/\alpha_4$. For the phase that order is about $17$; for QCD
at the $Z$ pole it is about $8.5$. The difference is not a difference of mechanism. It is the difference between
$\alpha_4=0.0581$ and $\alpha_s=0.1179$, and it buys the phase a factor of two in the optimal order and about four
orders of magnitude in the smallest term.

| theory | coupling at the reference scale | $1/\alpha$ | optimal order $n_*$ | smallest term $e^{-1/\alpha}$ |
|---|---|---|---|---|
| the phase at $M_X$ | $\alpha_4=0.0581$ | $17.2$ | $17$ | $2\times10^{-8}$ |
| the phase at $M_P$ | $\alpha_4=0.0135$ | $74.2$ | $74$ | $\approx10^{-32}$ |
| QCD at $m_Z$ | $\alpha_s=0.1179$ | $8.5$ | $8.5$ | $2.1\times10^{-4}$ |

Read down the last column and the phase's advantage is visible: at the matching scale its best possible accuracy is
four orders better than QCD's at the $Z$ pole, and at the Planck scale it is twenty-eight orders better. This is
asymptotic freedom doing for the *accuracy* of the expansion what it already did for the *size of the coupling*.

**The remainder is a statement about a truncation, not about the theory.** It says: if you stop at order $n$, the
error is the size of term $n+1$. It presumes an $n$ at which stopping is sensible. Above the optimal order no such
$n$ exists; below it the remainder is the ordinary first-omitted-term estimate. The phase lives comfortably below its
optimal order at every scale in the window, which is why the loop's $1.85\%$ is a fair error bar on any
one-loop primordial quantity.

**What the remainder cannot do.** It cannot bound the sum of all orders, because the sum does not converge. It
cannot be improved past order $17$, because past that the terms grow. And it cannot say anything about the
nonperturbative sector, which is not a term of the same series at all.

## The Weight and What It Bounds

The instanton weight is the exponential that multiplies every tunnelling configuration. It is not a term of the
perturbative series; it is the size of a sector the series never reaches.

$$
e^{-8\pi^{2}/g_4^{2}}=e^{-2\pi/\alpha_4}.
$$

The exponent is $2\pi/\alpha_4$, which is $\pi$ times the exponent of the loop's floor: the weight is the square of
the floor's exponential, up to the factor $\pi$ in the exponent. That is the arithmetic behind "thirty-nine orders":
at $M_X$ the floor is $e^{-17.2}=2\times10^{-8}$ and the weight is $e^{-108}=9\times10^{-48}$, and the ratio of logs
is $\pi$.

| where | $\alpha_4$ | $2\pi/\alpha_4$ | weight | orders below unity |
|---|---|---|---|---|
| the phase at $M_X$ | $0.0581$ | $108$ | $9.0\times10^{-48}$ | $47$ |
| the phase at $M_P$ | $0.0135$ | $465$ | $7.4\times10^{-203}$ | $202$ |
| QCD at $m_Z$ | $0.1179$ | $53$ | $7.5\times10^{-24}$ | $23$ |
| the corner's endpoint, $\alpha_4\to\infty$ | $\infty$ | $0$ | $1$ | $0$ |

The phase's weight at $M_X$ is twenty-four orders below QCD's at the $Z$ pole; at the Planck scale it is a hundred
and seventy-nine orders below it. The tunnelling sector of the phase is not merely small. At the energies where the
phase is used it is beyond any conceivable suppression.

**What the weight bounds.** The winding sectors exist: $\pi_3(\mathrm{SU}(4))=\mathbb{Z}$, so there are configurations
in every integer sector. What does not exist is a *gas* of them, because $\theta_4$ is removable twice and multiplies
a total derivative, so there is no angle to weight the sectors against one another. A single tunnelling event is
suppressed by the weight; a superposition of sectors is not available. The weight is therefore an upper bound on the
nonperturbative contribution, not a computed contribution: it says the sector cannot be larger than
$9.0\times10^{-48}$ times whatever multiplies it, and it does not say what multiplies it.

**Why that is the right kind of statement.** Where a series is truncated, one owes a remainder and can compute it.
Where a sector is not a term of the series, one owes a bound and can compute that instead. The phase's instanton
sector is of the second kind at every scale in the window, which is why the corpus calls the corner's content a
weight.

## The Two Questions

The distinction is easiest to hold as two questions, each with its own answer and its own domain.

| question | instrument | exists at $1/\alpha_4\to0$? | symmetric? | direction as $\alpha_4$ grows |
|---|---|---|---|---|
| how large is the next term? | remainder $\alpha_4/\pi$ | no: there is no next term to speak of | yes, an error bar | grows |
| how large can this whole sector be? | weight $e^{-2\pi/\alpha_4}$ | yes, and it rises to $1$ | no, an upper limit | grows, to $1$ |

The third column is the article's title. As $1/\alpha_4\to0$ — the strong-coupling endpoint — the perturbative series
has no radius of convergence, no optimal order and no first neglected term, so a remainder is not merely large, it is
undefined. The weight is still defined at every coupling, including the endpoint, where it equals one: the sector can
be as large as the whole. That is a vacuous bound, but it is a bound, and vacuity is a different failure from
nonexistence.

**The endpoint is honest and empty.** At strong coupling the phase has no calculation and one true sentence: the
nonperturbative sector is bounded by one. The corpus's phrase for this corner, *the strongest and the emptiest*, is
exactly right, and the two adjectives are the same fact seen from the two instruments.

**The misreadings, named.** Three are common and each is a category error:

- quoting $\pm9.0\times10^{-48}$ as an error bar, which treats an upper limit as a symmetric uncertainty;
- quoting the weight as "the next term after one loop", which places a nonperturbative sector thirty-nine orders
  below where the loop's own floor sits;
- quoting the remainder as a bound on all orders, which asks a truncated series to bound a sum it does not converge
  to.

None of the three is an arithmetic mistake. Each is a mistake about which question is being answered.

## Which Instrument the Phase Can Use Where

**In the window, the loop is the useful one.** From $M_X$ to $M_P$ the coupling is weak, the optimal order is
between $17$ and $74$, and the remainder ranges from $1.85\%$ down to $0.43\%$. Every tree-level statement of the
phase is priced by it, and it is the only printed error bar the phase owns.

**In the window, the bound is the reassuring one.** The weight falls from $10^{-47}$ to $10^{-202}$, so the
nonperturbative sector that the phase cannot compute is provably negligible at every scale where the phase is used.
That is a stronger statement than the loop can make, and it is available for exactly the reason the loop is not: the
weight does not need a series to exist.

**At the endpoint, only the bound survives.** Send $1/\alpha_4\to0$ and the remainder disappears with the series,
while the weight rises to one. The corner's content is then the trivial bound, and the honest summary of the
strong-coupling regime is that nothing can be computed and nothing can be excluded.

**Neither instrument travels.** The remainder does not bound the instanton sector, and the weight does not price the
loop. They are two functions of one imported number, and the phase's discipline is to keep the number, the
truncation and the sector in three separate columns.

## What This Article Adds

The corpus states the weight and states the remainder, in different corners and under different names. This article
puts them on one page, does the phase's arithmetic at the phase's own coupling — $1/\alpha_4=17$ against QCD's
$8.5$, floor $2\times10^{-8}$, weight $9.0\times10^{-48}$, thirty-nine orders apart — and states the distinction that
the corpus relies on but does not spell out: a remainder answers how large the next term is, a bound answers how
large the whole sector can be, and at $1/\alpha_4\to0$ only the second exists, because the first has nothing left to
truncate.

## Notation

| symbol | meaning |
|---|---|
| $\alpha_4$ | $g_4^2/4\pi$, the primordial coupling, imported at $M_X$ |
| $1/\alpha_4$ | the loop's expansion parameter and the corner's coordinate |
| $n_*$ | the optimal truncation order, $\approx1/\alpha_4$ |
| $e^{-1/\alpha_4}$ | the smallest term of the loop series |
| $e^{-2\pi/\alpha_4}$ | the instanton weight, $e^{-8\pi^2/g_4^2}$ |
| remainder | the first omitted term of a truncated series |
| bound | an upper limit on a sector that is not a term of the series |

## Further Reading

- [The Primordial Coupling: $b_0=34/3$, Asymptotic Freedom, and $\alpha_4$ Falling to $0.0135$](the-primordial-coupling.html). The import, the running, and the $1.85\%$ this article reads as a remainder.
- [Asymptotic But Not Convergent: Why $\alpha_s/\pi$ Is a Weight and Not a Remainder](asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder.html). QCD's version of the series: the factorial growth, the optimal order, and why the smallest term is the best accuracy available.
- [The One Error Bar the Phase Cannot Own: $\alpha_4/\pi$ and the Number It Was Matched To](the-one-error-bar-the-phase-cannot-own.html). Why the phase can print a remainder at all, and whose measurement it rests on.
- [The Dilute Instanton Gas Above $M_{\mathrm{VR}}$: No Condensate, a Quantised Helicity, and a Trace That Stays Zero](the-dilute-instanton-gas-above-m-c-no-condensate-a-quantised-helicity-and-a-trace-that-stays-zero.html). Why the weight does not become a gas.
- [The Theta Parameter and Strong CP in Biquaternionic Form](the-theta-parameter-and-strong-cp-in-biquaternionic-form.html). The removability of $\theta_4$, which is what denies the sectors a degeneracy.
- [The Particular Cases in the Primordial Phase, and What the Standard Model Adds](the-particular-cases-in-the-primordial-phase-and-what-the-standard-model-adds.html). The corner taxonomy in which the fifth limit is counted.
