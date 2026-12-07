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

## Thirty-Nine Orders, Taken Apart

The article's title number deserves its arithmetic, because "thirty-nine orders" is a difference of two logarithms
and not a quotient of two numbers.

**The two exponents.** The loop's floor is the term at the optimal order, $e^{-1/\alpha_4}$. The instanton's weight
is $e^{-2\pi/\alpha_4}$. So the weight is the floor raised to the power $\pi$ in the exponent:

$$
e^{-2\pi/\alpha_4}=\left(e^{-1/\alpha_4}\right)^{\pi}.
$$

At $M_X$, $1/\alpha_4=17.2$, so at the optimal order the floor is about $2\times10^{-8}$ and the weight, with
$2\pi/\alpha_4\approx108$, is $9.0\times10^{-48}$. In decades, $-7.7$ against $-47.0$: the difference is $39.3$, which
is the corpus's thirty-nine.

| quantity | exponent | value at $M_X$ | decades |
|---|---|---|---|
| remainder, $\alpha_4/\pi$ | none, it is $\alpha_4/\pi$ | $1.85\times10^{-2}$ | $-1.7$ |
| floor, $e^{-1/\alpha_4}$ | $17.2$ | $2\times10^{-8}$ | $-7.7$ |
| weight, $e^{-2\pi/\alpha_4}$ | $108$ | $9.0\times10^{-48}$ | $-47.0$ |

**Why the comparison is with the floor and not with the remainder.** Thirty-nine is the distance from the floor to
the weight. From the remainder to the weight it would be forty-five orders, which is also true and less informative:
the remainder is not the smallest thing the loop can say. The honest comparison is between the two *limits of
usefulness*, the best the series can do and the best the sector can be, and that distance is the factor $\pi$ in an
exponent.

**What the factor $\pi$ is.** It is not a deep number. The instanton action is $8\pi^2/g_4^2=2\pi/\alpha_4$ and the
Borel singularity that sets the floor is at $1/\alpha_4$; the ratio is $\pi$ because one is $8\pi^2/g^2$ and the other
is $4\pi/g^2$. A reader should not read more into it than that, and a reader should not read less: the $\pi$ is why
the two numbers are thirty-nine orders apart rather than seventeen.

## The Weight Across the Window

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The window is $M_{\mathrm{VR}}$ to $M_P$, and the weight is a different number at every scale in it.

| scale | $1/\alpha_4$ | $2\pi/\alpha_4$ | weight | decades |
|---|---|---|---|---|
| $M_{\mathrm{VR}}=8.169\times10^{-15}$ | $17.3$ | $109$ | $6\times10^{-48}$ | $-47$ |
| $M_X=7.516\times10^{-15}$ | $17.2$ | $108$ | $9.0\times10^{-48}$ | $-47$ |
| $3.268\times10^{-10}$ | $36.4$ | $229$ | $\approx10^{-99}$ | $-99$ |
| $M_P=0.3987$ | $74.2$ | $466$ | $8\times10^{-203}$ | $-202$ |

The third row is computed from the one-loop running with $b_0=34/3$ and is included only to show the middle of the
window; the two ends are the corpus's own evaluations, and the note rounds them to the range $10^{-47}$ to
$10^{-202}$. The weight at $M_{\mathrm{VR}}$ is a little smaller than at $M_X$ because the coupling is a little
smaller there and the exponent is one over the coupling, which is the only place in this article where the sign of a
small difference matters.

**What the table shows that a single number does not.** The weight is not a constant of the phase. It is a function
of the scale, and it moves by a hundred and fifty-five orders across a window in which the coupling moves by a factor
of four. That is the exponential's doing: a factor of four in $1/\alpha_4$ is a factor of four in the exponent, and a
factor of four in an exponent of two hundred is a hundred and fifty orders.

**The consequence for the corpus's prose.** Any sentence of the form "the phase's instantons are negligible" is
scale-free only because the weight is negligible at *every* scale in the window. At $M_{\mathrm{VR}}$ it is
$10^{-47}$; at $M_P$ it is $10^{-202}$. The statement is true everywhere and its margin is not uniform, and the table
is the honest way to say so.

## The Two Instruments Cannot See Each Other

The remainder and the weight are not two approximations to one quantity. They are invisible to each other, and that
is a sharper statement than "they answer different questions".

**The weight is invisible to the loop.** Expand $e^{-2\pi/\alpha_4}$ in powers of $\alpha_4$: every coefficient is
zero. The function is flat to all orders at $\alpha_4=0$, so no finite-order loop calculation can produce it, and no
improvement of the loop can reveal it. A series that has been computed to order $n$ says nothing about the weight, at
any $n$.

**The loop is invisible to the weight.** The weight is a number built from the action of one configuration. It
carries no information about the coefficients of the perturbative series; it does not know $b_0$, and it does not know
the two-loop remainder. A computation of the instanton determinant would not correct $\alpha_4/\pi$.

**Why they are still both about the same coupling.** Both numbers are functions of $\alpha_4$ alone, which is why
they are so easy to confuse. But one is a statement about the *series* the coupling generates and the other about the
*sectors* the topology generates, and the two structures are independent.

**What follows for bookkeeping.** They cannot be added. A reader who writes "the total error is $\alpha_4/\pi$ plus
$e^{-2\pi/\alpha_4}$" has added a remainder to a bound. The remainder says how large the next term of one series is;
the bound says how large a different sector can be. Since the bound is thirty-nine orders below the remainder's
floor, adding them changes nothing numerically — and the fact that the sum is dominated by the wrong term is exactly
why the addition is meaningless rather than merely small.

## What the Endpoint Looks Like From Both Sides

The limit $1/\alpha_4\to0$ is the strong-coupling corner, and the two instruments behave in opposite ways.

| $1/\alpha_4$ | remainder $\alpha_4/\pi$ | floor $e^{-1/\alpha_4}$ | weight $e^{-2\pi/\alpha_4}$ | what survives |
|---|---|---|---|---|
| $74$ (at $M_P$) | $0.43\%$ | $10^{-32}$ | $10^{-202}$ | both, and both tiny |
| $17$ (at $M_X$) | $1.85\%$ | $10^{-8}$ | $10^{-47}$ | both, and both small |
| $1$ | $32\%$ | $0.37$ | $0.0019$ | neither, cleanly |
| $0$ | divergent | $1$ | $1$ | only a trivial bound |

**The third row is the corner's edge.** At $1/\alpha_4=1$ the remainder is a third and the floor is a third, so the
series has no small parameter. The weight is $e^{-2\pi}=1.9\times10^{-3}$, which is small but no longer negligible
against an error of a third. So the phase leaves the regime where either instrument is informative at
$1/\alpha_4\sim1$, which is $\alpha_4\sim1$, which is a coupling of order one.

**The fourth row is the endpoint taken literally.** As $1/\alpha_4\to0$ the weight tends to one: the bound says the
sector can be as large as the whole thing, which is no bound at all. The remainder diverges, so the series has failed.
What "survives" is the bound, and it survives as a tautology. That is what the article means when it says that at
$1/\alpha_4\to0$ only the second exists: a bound is still a bound when it equals one, and a remainder is nothing when
it is infinite.

**Why the endpoint is worth stating.** It marks the boundary of the phase's usefulness as a *perturbative* theory. In
the whole window the phase has $1/\alpha_4\ge17$, so both instruments are comfortable. The endpoint is not a regime
the phase occupies; it is the direction in which the instruments cease to be instruments, and the article states it
because a bound that is never taken to its limit is a number without a domain.

## Why the Phase Sits at the Far End

Everything above is generic. What makes it the phase's arithmetic is where the phase's own coupling sits.

**The window is weakly coupled throughout.** $1/\alpha_4$ runs from $17.2$ to $74.2$, so the remainder runs from
$1.85\%$ to $0.43\%$ and the floor from $10^{-8}$ to $10^{-32}$. At no scale in the window is either instrument near
its edge.

**The practical consequence.** Every tree-level statement of the phase — the eleven rows, the seven vertex types,
the potential's coefficients — is protected against both the loop and the instanton sector by numbers the corpus can
print. The loop's protection is $1.85\%$; the instanton protection is $10^{-47}$. So a corpus article that computes a
tree-level primordial quantity and quotes no correction is not being careless: the two corrections are known to be
small, one as a remainder and one as a bound.

**The honest caveat.** "Known to be small" is a statement about the *sector*, and a sector bound does not tell you
what multiplies it. The corpus's dilute-instanton article says exactly this: there is no gas, because $\theta_4$ is
removable, so the weight bounds a single tunnelling event and not a sum over sectors. A reader who wants "the size of
the nonperturbative correction" is asking for a number the bound cannot give, and the article's discipline is to say
so.

**What would change the picture.** A completion in which $\alpha_4$ grew with energy would move the phase toward
$1/\alpha_4\sim1$, where neither instrument works. The phase's $b_0=34/3$ is positive, so it moves the other way, and
the corpus's asymptotic-freedom article is the reason the picture is stable. The two instruments are comfortable
because the coupling falls, and that is a fact about the content and not about the instruments.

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
