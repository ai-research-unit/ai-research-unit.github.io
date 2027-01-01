# __The Rate the Fixed Point Forces: $\Gamma\propto H$ and the No-Go for a Grain-Scale Rate__

----> <a href="../articles_physics_simplified/the-rate-the-fixed-point-forces-gamma-proportional-to-h-and-the-no-go-for-a-grain-scale-rate_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html) takes the creation rate $\Gamma$ as an input and reads the dark branch as the fixed point $\Gamma=3H$, where the count per proper volume is constant and $w_{\mathrm{eff}}=-1$. The rate is a rate per excitation per unit time, so a first guess for it is a number built out of the theory's own scales: the grain's frequency $l_P^{-1}$, a mass $m$, a density power. Can such a rate be $\Gamma$?

**The answer, first.** No. The fixed point, held against the one bound the corpus attaches to it, pins the rate to the expansion: $\lvert\Gamma/H-3\rvert<0.06$ over the observed epoch, i.e. $\Gamma$ must track $H$ to two per cent in $w_{\mathrm{eff}}$. A rate that is a fixed absolute number — the grain's frequency $1$, a mass, $\rho_d^{1/4}$, $\rho_d^{1/2}$ — keeps the bound only where $H$ lies within $2\%$ of the rate's value: fixed at $3H_0$ it fails at $z\simeq0.044$, and fixed at any other number it fails over the whole observed epoch. **The rate is a functional condition, not a parameter: it must be proportional to the expansion rate.**

**What the article does.** It fixes the objects and the bound (§*Objects and the Bound*), exhibits the failure of a constant rate (§*A Constant Rate Fails*), lists the scales and their values (§*The Scales That Are Excluded*), states the no-go (§*The No-Go*), gives what survives and its geometric reading (§*What Survives*), and collects the checks and the non-claims.

## Objects and the Bound

The effective equation of state is $w_{\mathrm{eff}}=-\Gamma/(3H)=-g/3$ with $g\equiv\Gamma/H$; the dark branch is the fixed point $g=3$ and the baryon branch is $g\simeq6.6$ ([Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html)). The one observational bound the corpus attaches to the rate is the $\Lambda$CDM bound
$$
\lvert1+w\rvert<0.02
\quad\Longleftrightarrow\quad
\left\lvert\frac{\Gamma}{H}-3\right\rvert<0.06 ,
$$
derived from $w_{\mathrm{eff}}=-g/3$ in [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), §*The One Observational Handle, and Why It Is Not Yet a Test*.

A background is needed to evaluate $H$ at a redshift; the one used is $\Lambda$CDM with $\Omega_\Lambda=0.7$ and $\Omega_m=0.3$,
$$
H(z)=H_0\sqrt{\Omega_m(1+z)^{3}+\Omega_\Lambda},\qquad H_0=1.18\times10^{-61}\ \ \text{(Planck units)} .
$$

## A Constant Rate Fails

A rate that is a fixed absolute number and is fixed at its present value, $\Gamma=\Gamma_0=3H_0=3.54\times10^{-61}$, gives $g(z)=\Gamma_0/H(z)=3H_0/H(z)=3/(H/H_0)$. Evaluated:

| $z$ | $H/H_0$ | $g=\Gamma/H$ | $w_{\mathrm{eff}}=-g/3$ | $\lvert1+w\rvert$ | status |
|---|---|---|---|---|---|
| $0$ | $1$ | $3.00$ | $-1.00$ | $0$ | inside |
| $0.044$ | $1.020$ | $2.94$ | $-0.98$ | $0.020$ | at the bound |
| $0.5$ | $1.309$ | $2.29$ | $-0.76$ | $0.24$ | outside |
| $1$ | $1.761$ | $1.70$ | $-0.57$ | $0.43$ | outside |
| $2$ | $2.966$ | $1.01$ | $-0.34$ | $0.66$ | outside |

**Proposition (a constant rate satisfies the bound only to $z\simeq0.04$).** With $\Gamma=\Gamma_0=3H_0$ fixed at $z=0$, $\lvert\Gamma/H-3\rvert<0.06$ holds for $z$ up to $0.044$ and fails beyond it.

*Proof.* $\Gamma/H=3H_0/H(z)$ is $2.94$ at $z=0.044$ ($H/H_0=1.0205$) and $2.29$ at $z=0.5$ ($H/H_0=1.309$); the ratio falls monotonically, so it leaves the band $(2.94,3.06)$ at $z\simeq0.044$.

**What the table says.** $\lvert1+w\rvert$ reaches $0.24$ by $z=0.5$ — a factor of twelve above the bound. A rate that is a fixed number is not a slightly wrong candidate; it is excluded at the first epoch at which $H$ departs from its present value, which the data reach within a redshift of a few hundredths.

## The Scales That Are Excluded

Only one scale in the corpus lies within a factor of a few of $3H_0$, and it is the square root of the dark density: $1.05\times10^{-61}$ against $3.54\times10^{-61}$. Collected, with the epoch at which each fixed number equals $3H(z)$ — one crossing at most, since $3H(z)$ rises monotonically with $z$:

| candidate rate | its value in Planck units | where it equals $3H(z)$ | what the bound does |
|---|---|---|---|
| $l_P^{-1}$ (the grain's frequency) | $1$ | at $1+z\simeq1.4\times10^{40}$ | the bound holds only within $\Delta\ln(1+z)\simeq0.013$ of the crossing; the crossing is far outside the observed epoch |
| a mass $m$ (an excitation's rest frequency) | any fixed $m$ | once, at $3H(z)=m$, if $m\ge3H_0$; never if $m<3H_0$ | the bound holds only within $2\%$ in $H$ of the crossing; for $m<3H_0$ it fails over the whole epoch |
| $\rho_d^{1/4}$ (the dark density's fourth root) | $3.24\times10^{-31}$ | at $1+z\simeq1.4\times10^{20}$ | as the grain's frequency: the crossing is outside the observed epoch |
| $\rho_d^{1/2}$ | $1.05\times10^{-61}$ | never for $z\ge0$: below $3H_0$ | fails at $z\simeq0.044$ |
| $3H_0$ | $3.54\times10^{-61}$ | at $z=0$ | fails beyond $z\simeq0.044$ (§*A Constant Rate Fails*) |
| $3H(z)$ | $3.54\times10^{-61}$ today | always | survives: it is the expansion rate |

**Remark (why every scale fails the same way).** Each scale of the first four rows is a fixed number, and every fixed number fails by the proposition above: $H(z)$ varies by a factor $3$ between $z=0$ and $z=2$ while a fixed rate does not vary at all. The dark density's square root is the only scale near $3H_0$ — in the dark branch $H\propto\rho_d^{1/2}$ — **which is the same statement** as $\Gamma\propto H$: a rate $\Gamma=\digamma\,\rho_d^{1/2}$ is a rate proportional to $H$ with the coefficient $\digamma$ read off the de Sitter relation. So one candidate is not excluded: it is the surviving form, with its coefficient re-expressed.

## The No-Go

**Proposition (no grain-scale or density-scale rate is $\Gamma$).** Let the creation rate be a fixed function of the corpus's own scales — $l_P$, a mass $m$, $\rho_d$ — with no dependence on $H$. Then the fixed point $\Gamma=3H$ holds at no more than one epoch, and the bound holds only in an interval of $z$ around it of width $\Delta\ln(1+z)\simeq0.013$ (since it requires $H$ within $2\%$ of the rate's value; for the crossing at $z=0$ that interval is $z\lesssim0.044$). A rate consistent with the bound over the observed epoch therefore satisfies
$$
2.94<\frac{\Gamma}{H}<3.06\quad\text{at every observed }z ,
$$
and the simplest form that does so is $\Gamma=cH(z)$ with $c=3\pm0.06$.

*Proof.* The first statement is the proposition of §*A Constant Rate Fails* applied to the value of the rate at the one epoch where it equals $3H$: a fixed number equals $3H(z)$ at one $z$ at most, and equals it, in general, at none — $3H(z)=3H_0\sqrt{\Omega_m(1+z)^{3}+\Omega_\Lambda}$ is monotone increasing in $z$ and equals $3H_0$ at $z=0$, so a fixed rate crosses it once if it exceeds $3H_0$ and never otherwise. The second is the restatement of the bound: $\lvert\Gamma/H-3\rvert<0.06$ over the epoch is $\Gamma/H\in(2.94,3.06)$, and that is $c=3\pm0.06$ when the ratio is constant.

**What the no-go does and does not say.** It says that the rate the fixed point needs cannot come from the grain, from a mass, or from a power of the dark density, because all of those are constants and a constant keeps the bound only in a narrow interval around one epoch. It does not say that the *coefficient* $c$ is derived: $c=3$ is the fixed point's own value chosen to give $w_{\mathrm{eff}}=-1$, and the bound is what pins it to two per cent. And it does not exclude a rate whose functional form is different from $H$ — a rate that tracks $H$ to within six per cent over the observed epoch could be $H$ times a slowly varying function; the form $\Gamma=cH$ is the simplest that survives.

## What Survives

**The geometric reading.** With $\Gamma=3H$, the count per excitation grows as $\mathrm{d}N/N=3H\,\mathrm{d}t'=3\,\mathrm{d}\ln a$: three events per excitation per $e$-fold of expansion, i.e. **one event per excitation per $1/(3H)$ of proper time** — the mean time between events of one excitation is a third of the expansion time. The rate is a rate per excitation and the expansion supplies exactly the clock: this is the one dimensionless coincidence the model carries, and it is a coincidence the fixed point writes.

**The count.** $\Gamma=cH$ integrates to $N\propto a^{c}$: $N\propto a^{3}$ at the fixed point, the corpus's $n\propto a^{0}$ statement, and $n\propto a^{c-3}$ in general.

**What the coefficient's status is.** $c=3$ is chosen (it is the fixed point), and the data pin it to $3\pm0.06$; nothing in the corpus computes it. The no-go's content is therefore about the **shape** of $\Gamma$ — its dependence on $H$ — and not about the number.

## Checks

1. **The rate bound.** $\lvert1+w\rvert<0.02$ with $w=-g/3$ is $\lvert g-3\rvert<0.06$: $g\in(2.94,3.06)$.
2. **The constant-rate failure.** $g=3H_0/H(z)$ is $2.94$ at $z=0.044$, $2.29$ at $z=0.5$, $1.70$ at $z=1$, $1.01$ at $z=2$; $\lvert1+w\rvert$ is $0.02,0.24,0.43,0.66$; the band is left at $z=0.044$.
3. **The scales.** $3H_0=3.54\times10^{-61}$, $\rho_d^{1/2}=1.05\times10^{-61}$, $\rho_d^{1/4}=3.24\times10^{-31}$, $l_P^{-1}=1$ in Planck units. The crossings of $3H(z)$: $1+z\simeq1.4\times10^{40}$ for $l_P^{-1}$ and $1.4\times10^{20}$ for $\rho_d^{1/4}$ (solving $3H_0\sqrt{\Omega_m(1+z)^{3}+\Omega_\Lambda}=$ the rate), and none for $\rho_d^{1/2}$, which is $3.4$ times below $3H_0$. No scale except the expansion rate keeps the bound over the epoch.
4. **The counting.** $\mathrm{d}N/N=3H\,\mathrm{d}t'=3\,\mathrm{d}\ln a$, so $\Delta t'=1/(3H)$ per event per excitation and $N\propto a^{3}$.

## What This Article Does Not Claim

- It does not derive the coefficient: $c=3$ is the fixed point's own value; the bound constrains it, nothing computes it.
- It does not derive that the expansion is the only clock available: it states that any candidate rate built from the corpus's own scales is a constant and fails.
- It does not claim a test: the bound constrains the shape of an input, and the corpus's own conditions for a test require a derived quantity ([What Would Count as a Test: The Four Conditions and the Barrier of Empirical Equivalence](what-would-count-as-a-test-the-four-conditions-and-the-barrier-of-empirical-equivalence.html)).
- It does not claim the bound applies to a running $w$ — the corpus's $\lvert1+w\rvert<0.02$ is the bound on a constant $w$; $w_{\mathrm{eff}}(z)$ enters the fixed point necessarily running if $g$ is not constant, and that comparison with data is not made here.

The rate is the medium's number; the field whose count the rate changes is the excitation layer, (O6), which is the field the probability fluid reads.

**The probability fluid and the excitation content.** The probability fluid of the fluid corpus is the polar reading of one element of $\mathbb B$ at each event, a function of its eight real data alone, and it carries no equation of its own. This block labels that element the **excitation content**: its equation is the excitation layer, (O6), $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, with the polar word, the pair and $\digamma_{\mathrm{qnt}}$, recorded as the corpus's and imported ([The Equations of the Particle Ocean](the-equations-of-the-particle-ocean-an-ocean-with-a-tide-and-no-water.html), [The Drops and the Water](the-drops-and-the-water-the-excitation-layer-the-two-wave-speeds-and-the-selection-gap-in-equation-language.html)). So **the probability fluid describes the excitation content on the medium, and is not the medium**: the medium's only wave equation is the metric's, (O5), the water's own wave equation is the one the ocean lacks, and identity is refused on five counts — carrier, variables, frame, domain, order ([The Spacetime Medium and the Probability Fluid](the-spacetime-medium-and-the-probability-fluid-constitutive-response-constituent-substance-and-the-excitation-content.html)). The relation is a labelling and not a derivation: no source $T_{\imath\jmath}$ from the excitations' stress in (O5), no coefficient from the grain in (O6), the sectors coupling only through the Lorentz rotor conjugation — the two absences being the selection gap written as equations. It gives no Born weight, no frequency and no stochastic law ([Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), §*The Excitation Content and the Probability Fluid*).

## Summary

- The fixed point needs $\Gamma=3H$; the corpus's one rate bound, $\lvert1+w\rvert<0.02$, is $\lvert\Gamma/H-3\rvert<0.06$.
- A constant rate fixed at $3H_0$ satisfies the bound only to $z\simeq0.044$; by $z=0.5$ it gives $w_{\mathrm{eff}}=-0.76$ and $\lvert1+w\rvert=0.24$, twelve times the bound.
- No grain-scale or density-scale rate survives: $l_P^{-1}=1$, a mass, $\rho_d^{1/4}=3.24\times10^{-31}$ are fixed numbers, each equals $3H(z)$ at one $z$ at most, and the bound is kept only within $2\%$ in $H$ of that crossing; $\rho_d^{1/2}=1.05\times10^{-61}$ is near $3H_0$ only because in the dark branch $H\propto\rho_d^{1/2}$, which is the surviving form re-expressed.
- **The no-go.** Any rate consistent with the bound over the observed epoch is $\Gamma=cH(z)$ with $c=3\pm0.06$: the rate must be proportional to the expansion rate.
- With $\Gamma=3H$ the rate is one event per excitation per $1/(3H)$ of proper time, and $N\propto a^{3}$.
- **The failure case.** The coefficient is not derived — $c=3$ is chosen and only pinned; the no-go constrains the shape of an input, and the corpus has no derivation of the shape either.

## Summary of Notation

| symbol | reading |
|---|---|
| $\Gamma$ | creation rate, $\Gamma=\dot N/N$; the input |
| $g$ | $\Gamma/H$; fixed point $3$, baryon branch $6.6$ |
| $w_{\mathrm{eff}}$ | $-g/3$; the effective equation of state |
| $H(z)$, $H_0$ | expansion rate; its present value $1.18\times10^{-61}$ in Planck units |
| $\Omega_m$, $\Omega_\Lambda$ | $0.3$, $0.7$: the background used |
| $c$ | the coefficient of the surviving form $\Gamma=cH$; $3\pm0.06$ |
| $l_P$, $m$, $\rho_d$ | the grain's minimum edge; a mass; the dark density |
| $\Delta t'$ | mean time between events of one excitation, $1/(3H)$ |

## Further Reading

- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for $w_{\mathrm{eff}}=-\Gamma/(3H)$ and the bound $|1+w|<0.02$.
- [Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html), for the fixed point, $n\propto a^{g-3}$, the dark branch and the baryon branch.
- [What Would Count as a Test: The Four Conditions and the Barrier of Empirical Equivalence](what-would-count-as-a-test-the-four-conditions-and-the-barrier-of-empirical-equivalence.html), for why a bound on an input is not a test.
- [Micro-Grain, Open Problems and Observational Status](micro-grain-open-problems-and-observational-status.html), for the open coupling that sets $\Gamma$ and the grain's scale.
- [The Equations of the Particle Ocean: The Status Ledger](the-equations-of-the-particle-ocean-the-status-ledger.html), for the status of every statement used here.
- [The Covariant Continuity of the Events and the Ambiguity of the Exchange](the-covariant-continuity-of-the-events-and-the-ambiguity-of-the-exchange.html), for the same rate written covariantly.
