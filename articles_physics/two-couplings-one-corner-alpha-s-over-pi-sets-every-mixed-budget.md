# __Two Couplings, One Corner: $\alpha_s/\pi$ Sets Every Mixed Budget__


----> <a href="../articles_physics_simplified/two-couplings-one-corner-alpha-s-over-pi-sets-every-mixed-budget_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *What the Coefficient Is For* sub-slot of the classical limit, corner 1. The loop
corner is reached by sending $\varepsilon_{\mathrm{cls}}\to0$ at fixed content, and a loop correction is priced by the coupling the loop
carries. The content has two gauge groups, so the corner appears to have two prices. Is it two corners, or one corner
with a divided budget, and which number does a calculation that carries both relics actually quote?

**The claim.** It is one corner with two remainders. The strong sector's is
$\alpha_s/\pi=0.1179/\pi=3.75\times10^{-2}$ and the electromagnetic sector's is
$2\alpha_u=0.0011614/\pi=2.32\times10^{-3}$, a factor $16.2$ apart. A calculation that carries both relics is priced
by the larger, because errors add in quadrature and the larger square dominates: the strong sector spends $99.6\%$ of
the budget, and no improvement in electromagnetic precision recovers what the strong sector has already spent.

**The answer.**

$$
\boxed{\;
\frac{\alpha_s}{\pi}=3.75\times10^{-2},
\qquad
2\alpha_u=2.32\times10^{-3},
\qquad
\frac{\alpha_s/\pi}{2\alpha_u}=16.2,
\qquad
\frac{(\alpha_s/\pi)^{2}}{(\alpha_s/\pi)^{2}+(2\alpha_u)^{2}}=0.996
\;}
$$

**What this article is not.** It is not a claim that the two sectors share a subtraction. They do not: the two beta
functions are two computations and a mixed diagram carries one divergence but two independent runnings. It is not
the statement that the two couplings are one coupling, which is false; and it is not an argument that the loop corner
is two corners, which would double a count that stays at seven.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The two numbers
are $\alpha_s(M_Z)=0.1179$ and $\alpha_u(0)=1/861.023=0.0011614$, both among the nineteen. The corner deletes no row of
the forty-nine; it deletes the corrections to them, and the loop adds pieces outside the tree census, which
[the loop-induced-pieces article](../articles_physics/the-loop-induced-pieces-the-tree-level-census-omits.html)
separates from the rows.

## The Corner and Its Two Remainders

The classical limit is one move, and the move does not know how many gauge groups the content has.

**The move.** The generating functional is expanded around its saddle, and the first correction is the Gaussian
determinant. The determinant is one object. When the quadratic operator is block diagonal in the gauge sectors, its
logarithm is a sum of one term per block, and each term carries the coupling of its block. That is the whole origin
of the two numbers: one determinant, two blocks, two coefficients.

**Why the corner is still one corner.** A corner is a limit, and the limit is taken once. The endpoint is $\varepsilon_{\mathrm{cls}}=0$;
nothing is sent to zero stratum by stratum. What differs between the blocks is the rate at which the expansion
approaches the endpoint, and that rate is a property of the coupling, not of the coordinate. One coordinate, one
corner, two rates.

**What the two rates are.** The strong rate is read at the $Z$ mass,
$\alpha_s(M_Z)=0.1179$, so one strong loop costs $3.75\times10^{-2}$. The electromagnetic rate is read at zero
momentum, $\alpha_u(0)=0.0011614$, so one electromagnetic loop costs $2.32\times10^{-3}$. The ratio is $16.2$, and it
is a ratio of couplings at two different scales, which is why it is quoted with both scales.

**What the corner deletes.** It deletes no row. A loop corrects a coefficient, and the coefficient is already in the
row; the correction changes its value and not its existence. The corner is therefore the only one in the seven whose
discarded piece is invisible in the density: there is no row to point at, only a number by which a row's coefficient
moves.


**Why the two rates differ.** Two things set a coupling's size at a scale: the value the coupling has there, and the
way it runs to that scale. The strong coupling is asymptotically free, so it is large at low scales and small at high
ones; the electromagnetic coupling is not, so it grows very slowly. At the $Z$ mass the two are read at the same
energy, and there the strong coupling is sixteen times the electromagnetic one. The comparison is a comparison of two
couplings at one scale, not of two theories, and it says nothing about which sector a given process is more sensitive
to.


## The Budget of a Mixed Calculation

A calculation that carries both relics has an error, and the error is a sum of two squares.

**The shape of the error.** Write the two first neglected terms as $c_s\alpha_s/\pi$ and $c_e2\alpha_u$, with
$c_s$ and $c_e$ of order one and process dependent. The truncation error is not their sum, because the two sectors
are independent coordinates: it is

$$
\delta=\sqrt{\left(c_s\frac{\alpha_s}{\pi}\right)^{2}+\left(c_e2\alpha_u\right)^{2}}.
$$

Independence is the statement that no order in one coupling determines an order in the other. It is not a statement
that the two diagrams are different; it is a statement that the two series have separate first neglected terms.

**The arithmetic.** With unit coefficients,

$$
\delta=\sqrt{(3.75\times10^{-2})^{2}+(2.32\times10^{-3})^{2}}
=\sqrt{1.409\times10^{-3}+5.40\times10^{-6}}
=3.76\times10^{-2}.
$$

The second term changes the first by $0.2\%$. The budget is the strong one, and the electromagnetic term is a
correction to the error bar and not to the answer.

**The table.** The shares are the squares, because that is how independent errors compose.

| sector | coupling at its scale | one loop | square | share of the variance |
|---|---|---|---|---|
| strong | $\alpha_s(M_Z)=0.1179$ | $3.75\times10^{-2}$ | $1.409\times10^{-3}$ | $0.996$ |
| electromagnetic | $\alpha_u(0)=0.0011614$ | $2.32\times10^{-3}$ | $5.40\times10^{-6}$ | $0.004$ |
| both | two independent series | $3.76\times10^{-2}$ | $1.414\times10^{-3}$ | $1.000$ |

The table is the article's whole content in three rows: one corner, two remainders, and a total that is the larger
one to three digits.

**What a mixed process is.** A hadronic contribution to a muon's magnetic moment, a QCD correction to a
Drell–Yan cross section, a strong-interaction contribution to a weak decay rate: each carries a strong loop and an
electromagnetic loop, and each is priced by the same pair. The process decides the coefficients $c_s$ and $c_e$; it
does not decide which is larger.


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The scale decides the pair.** A process whose strong loop is read at $3.27\times10^{-20}$ and whose electromagnetic loop is
read at the electron mass carries a ratio near $100$, not $16.2$. A process at the $Z$ pole carries $16.2$. The pair
of remainders is a function of the process's own scales, so "the strong sector spends the budget" is a statement
about the electroweak-scale processes this corpus mostly discusses. At any scale where the strong coupling is above
$0.3$ the third row of the table is the strong row to three digits, and at the $\tau$ mass the ratio is $45$.


## What Electromagnetic Precision Cannot Buy

The asymmetry is not a statement about how well the two couplings are known. It is a statement about which square
is larger.

**A factor of ten.** Suppose the electromagnetic coupling were known and computed a factor of ten better, so that
its first neglected term fell to $2.32\times10^{-4}$. The total becomes

$$
\delta'=\sqrt{(3.75\times10^{-2})^{2}+(2.32\times10^{-4})^{2}}=3.754\times10^{-2},
$$

a change of $0.16\%$ in the error bar. The strong sector's term is unchanged, because it was never the one being
improved.

**Why the improvement does not transfer.** The two remainders are functions of two different couplings evaluated at
two different scales. A better measurement of $2\pi\alpha_u$ moves the second and leaves the first. There is no
renormalisation-group equation that trades one for the other: the mixed diagram's single divergence is subtracted
once, but the two beta functions remain two, and the cancellation of the divergence does not make the finite
remainders equal.

**The counterfactual.** The budget would be electromagnetic if the strong coupling were the smaller. At the $Z$ mass
it is not; at a scale far above the top it still is not, because asymptotic freedom makes $\alpha_s$ fall only
logarithmically. There is no accessible scale at which $3.75\times10^{-2}$ becomes smaller than $2.32\times10^{-3}$
except inside the strong sector's own far ultraviolet, where the expansion in $\frac{1}{2\pi}$ has long since been replaced
by the expansion in $1/\alpha_s$.

**The rule.** Quote the larger. A calculation that reports an electromagnetic error and omits the strong one has
reported the smaller square and called it the budget.


**A worked mixed number.** The muon's anomalous moment is $1.1659\times10^{-3}$. The purely electromagnetic part is
$1.1658\times10^{-3}$; the hadronic part is about $6.9\times10^{-8}$, which is $0.006\%$ of the total; the weak part
is $1.5\times10^{-9}$. The hadronic piece sits far below one strong loop's $3.75\times10^{-2}$ because it enters at
two loops with two electromagnetic vertices attached, and each vertex costs $2\alpha_u$. A strong loop's price is a
ceiling on what a strong correction can cost, not a fixed surcharge on every mixed number.

**What that does to the rule.** The rule holds where it applies: when a process carries one strong loop and one
electromagnetic loop at the same order, quote the strong one. It does not license the claim that every hadronic
contribution is four per cent of its observable. The distinction is the order at which the strong loop enters, and an
honest budget names that order as well as the two couplings.

**Why the mixed case is the common case.** Almost nothing in the content couples to one gauge group only. The quark
carries colour and charge; the $W$ couples to both sectors through the mixing; the Higgs couples to the masses that
the two sectors generate. A calculation that keeps both is the default, and a calculation that keeps one has to
justify the omission. The corner's two-remainder budget is therefore not a special case but the ordinary one.

**How the claim could fail.** The claim is that a mixed calculation is priced by its strong remainder. It would fail
if some mixed observable were known to better than $3.75\times10^{-2}$ relative while carrying an uncancelled strong
loop. The electron's anomalous moment is the near miss: it is known to $10^{-10}$ relative and carries no coloured
loop at one order, so its budget is purely electromagnetic. The comparison of the electron's error bar with a
hadronic one, at the same order, is the direct test of the rule, and it is a test that has already been run.



## The Refusal

The corner refuses three things, and each refusal is a sentence in the density.

**It refuses a single loop error.** There is no number called "the loop correction" that applies to both sectors.
The corner has one coordinate and two couplings, and the error is a vector with two components, not a scalar.

**It refuses a common subtraction.** One subtraction for two sectors was proposed for this corner and is false. The
two runnings are two computations: $\alpha_s$ runs because the gluon and quark loops carry colour, $2\pi\alpha_u$ runs
because the charged loops carry charge, and the coefficients of the two beta functions are different functions of
the content. A single divergence in a mixed diagram cancels once; it does not fuse the two remainders.

**It refuses the recovery.** No electromagnetic precision recovers the strong sector's spent budget. This is the
one refusal with a number attached: the strong share is $99.6\%$, and improving the other share by a decade moves it
to $99.96\%$. The limit of infinite electromagnetic precision is a budget that is entirely strong.

**What remains true.** The corner is still the weakest in the sense that it changes no formula and deletes no row.
Its two remainders are corrections to coefficients, and the coefficients are the ones the display prints. That is
why the corner can be used everywhere and why its budget has to be quoted everywhere with both numbers.

## What This Article Adds

The corpus states the two loop weights separately, in the running article and in the electrodynamic articles, and
[the weight-versus-remainder article](../articles_physics/asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder.html)
says what kind of number $\alpha_s/\pi$ is. What is not already in the corpus is the arithmetic of carrying both at
once: the quadrature, the $16.2$ ratio, the $99.6\%$ share, and the statement that a decade of electromagnetic
improvement moves the total by $0.16\%$. The one thing this article adds is that sentence with its numbers.

## Notation

| symbol | meaning |
|---|---|
| $\alpha_s(M_Z)$ | the strong coupling at the $Z$ mass, $0.1179$ |
| $2\pi\alpha_u(0)$ | the fine-structure constant at zero momentum, $0.0011614$ |
| $\alpha_s/\pi$ | one strong loop's weight, $3.75\times10^{-2}$ |
| $2\alpha_u$ | one electromagnetic loop's weight, $2.32\times10^{-3}$ |
| $c_s,c_e$ | process-dependent coefficients of the first neglected terms |
| $\delta$ | the quadrature sum of the two neglected terms |

## Further Reading

- [Asymptotic but Not Convergent: Why $\alpha_s/\pi$ Is a Weight and Not a Remainder](../articles_physics/asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder.html). What kind of number the strong weight is.
- [Several Factors, One Coefficient Per Group, and No Mixing at One Loop](../articles_physics/several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop.html). Why the two runnings are two computations.
- [The Loop-Induced Pieces the Tree-Level Census Omits](../articles_physics/the-loop-induced-pieces-the-tree-level-census-omits.html). The pieces a loop adds outside the rows.
- [Asymptotic Freedom and the Running of the Strong Coupling](../articles_physics/asymptotic-freedom-and-the-running-of-the-strong-coupling.html). Where $0.1179$ is read.
