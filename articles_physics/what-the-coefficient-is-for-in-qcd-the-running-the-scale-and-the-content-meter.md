# __What the Coefficient Is For in QCD: The Running, the Scale, and the Content Meter__

----> <a href="../articles_physics_simplified/what-the-coefficient-is-for-in-qcd-the-running-the-scale-and-the-content-meter_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** $b_0=11-\tfrac23N_f$ is a number, and this section states what it is *for*: four uses, each a different
question answered by the same coefficient. The running makes the coupling a function of the scale; the scale is what
the running leaves behind; the flavour thresholds make the coefficient a content meter; and the trace anomaly makes it
a statement about the proton's mass.

**Why a short article.** Because the coefficient is computed in section 12 and its consequences are owned by four
existing articles. This section's job is to say which consequence answers which question, and to state the numbers with
the scheme qualifications they need.

**The one-line statement.** One coefficient, four uses, and three numbers that are only meaningful with a scheme
attached.

## The Running

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The statement.** $\alpha_s(\mu)$ decreases with $\mu$. The measured values are
$\alpha_s(M_Z)=0.1179\pm0.0010$, $\alpha_s(m_\tau)=0.33$, and $\alpha_s(6.535\times10^{-20})\approx0.3$; the slope between
them is $b_0/2\pi$ in the variable $1/\alpha_s$.

**What it buys.** The statement that the strong interaction is weak at short distances, which is the reason the parton
model works and the reason a perturbative calculation at a hard scale is meaningful at all.

**What it costs.** Nothing, and that is the point: asymptotic freedom is not an assumption about the world, it is a
consequence of the sign of a coefficient computed from the field content.

## The Scale

**Dimensional transmutation.** $\Lambda=\mu_0\exp\big(-2\pi/b_0\alpha_s(\mu_0)\big)$, with
$\Lambda^{(5)}_{\overline{\mathrm{MS}}}\approx2.843\times10^{-18}$.

**What the scale is.** The scale at which the coupling, run down from a measured value, becomes of order one. It is not
a parameter of the action; it is what the action's single dimensionless coupling turns into when the regulator is
removed.

**Why the qualification matters.** $\Lambda$ is defined only relative to a scheme and an order; the one-loop
coefficient is scheme-independent, the two-loop one is within a class, the three-loop one is not, and $\Lambda$ inherits
the difference. Comparing $\Lambda$ in two schemes compares two numbers that are both correct and not equal.

## The Content Meter

**The statement.** $b_0$ is linear in $N_f$, so it counts the flavours that are light at the scale in question. A
flavour whose mass is below $\mu$ contributes $-\tfrac23$; above, it is integrated out and does not.

**What it means.** The effective number of flavours is a function of the scale, and the coefficient is piecewise linear
with the mass thresholds as breakpoints. This is why $\Lambda$ is quoted with a superscript, and why the matching
conditions at each threshold exist.

**The limit.** At $N_f=17$ the coefficient changes sign and the theory is no longer asymptotically free. That is a
statement about matter content, not about the gauge group, and it is the sharpest illustration in the corpus that a
coefficient can be a fact about the world.

## The Trace Anomaly

**The statement.** $\langle\Theta^{\imath}_{\imath}\rangle=(\beta_{g_s}/2g_s)\langle\sum GG\rangle+\sum_fm_f\langle\bar q_fq_f\rangle$.

**What it means for the proton.** The second term is a few per cent of the mass; the first is the rest. So the proton's
mass is, to a good approximation, the energy of its gluon field — a number produced by the same coefficient that
produces the running, read in a different place.

**Why it is worth stating twice.** Because it is the only place in the category where the coefficient produces a
number about a bound state, and because the same identity is the reason a massless quark still contributes to a mass.

## The Running, Written as a Relation Between Measurements

**The statement as a prediction.** Take a measurement of $\alpha_s$ at one scale and a measurement at another; the
coefficient predicts the ratio. The prediction is not a value but a *relation*, and it is falsifiable in a way a single
number is not.

**The formula.** At one loop,

$$
\frac{1}{\alpha_s(\mu_2)}=\frac{1}{\alpha_s(\mu_1)}+\frac{b_0}{2\pi}\ln\frac{\mu_2}{\mu_1},
$$

so the inverse coupling is linear in the logarithm with slope $b_0/2\pi$ per unit $\ln\mu$, scaled by the effective
$N_f$. The linearity is the one-loop statement; the curvature of $1/\alpha_s$ against $\ln\mu$ measures the two-loop
coefficient.

**What the linearity tests.** That the coefficient's value is $11-\tfrac23N_f$ and not something else. The measured
slope, in units of $2\pi$, is $11-\tfrac23N_f$ over the range where $N_f$ is constant, and the agreement holds from
$\mu\approx6.535\times10^{-20}$ to the $Z$ pole.

**Why the relation is robust.** Because it is a ratio of measurements of the same quantity at different scales, and
the scheme's arbitrariness cancels in the ratio at leading order. The statement is the renormalisation group's, and it
is the coefficient's cleanest use.

**What the relation cannot do.** It cannot predict the absolute value; a single measurement fixes it and the rest are
predictions. It also cannot extend below the scale where the perturbative expansion fails, and the failure is a
statement about the expansion and not about the coefficient.

**The step from relation to explanation.** The coefficient explains *why* the relation exists: because the
self-energy's divergence is nonzero and proportional to the colour weights. A theory with $b_0=0$ would have a
scale-independent coupling, and the coefficient's value is what makes the strong interaction's strength a function of
the scale.

## Dimensional Transmutation, Derived

**The classical situation.** The classical density has one dimensionless coupling and the masses. In the massless
limit the theory has no scale at all: the only dimensionful quantity is the volume, and the theory is scale-invariant.

**The quantum situation.** The renormalised coupling depends on $\mu$. The renormalisation group equation
$\mu\,\mathrm d\alpha_s/\mathrm d\mu=-b_0\alpha_s^2/2\pi$ has the solution $\alpha_s(\mu)=2\pi/(b_0\ln(\mu/\Lambda))$,
and the integration constant $\Lambda$ has dimension one.

**Where $\Lambda$ comes from.** From the requirement that the theory be independent of $\mu$: the coupling's running
must be compensated by a scale, and the compensating scale is $\Lambda$. The statement is dimensional transmutation: a
dimensionless parameter plus a quantum anomaly produces a dimensionful scale.

**The conversion.** $\Lambda=\mu_0\exp\bigl(-2\pi/b_0\alpha_s(\mu_0)\bigr)$. The exponential is not a small correction:
with $\alpha_s(\mu_0)\approx0.1$ and $b_0=9$, the exponent is about $-7$ and the scale is five orders of magnitude
below the reference scale. This is why the strong scale is so far below the Planck scale without any small parameter.

**What $\Lambda$ explains.** That the strong interaction's scale is generated and not put in. The classical theory
has no scale; the quantum theory has one, and it is a consequence of the coefficient.

**What $\Lambda$ does not explain.** Why it has the value it does. The value is fixed by the measured coupling at a
reference scale, and the exponential's sensitivity makes the value a measurement rather than a prediction. A change of
a few per cent in $\alpha_s(M_Z)$ changes $\Lambda$ by tens of per cent.

**The scheme dependence, restated.** $\Lambda$ is defined by the one-loop solution and therefore depends on the scheme
and on the effective $N_f$. The category quotes $\Lambda_{\overline{\mathrm{MS}}}^{(5)}\approx2.843\times10^{-18}$ and
states both qualifiers every time.

## The Content Meter, Counted

**The statement.** $b_0$ is linear in $N_f$, so it counts the flavours light at the scale. The effective number of
flavours is the number of quarks with $m_f\ll\mu$, and it steps at each mass threshold.

**The table.** At $\mu\ll m_c$: $N_f=3$, $b_0=9$. Between $m_c$ and $m_b$: $N_f=4$, $b_0=\tfrac{25}{3}$. Between $m_b$
and $m_t$: $N_f=5$, $b_0=\tfrac{23}{3}$. Above $m_t$: $N_f=6$, $b_0=7$.

**What the steps mean.** The coupling's slope flattens as flavours are added, because each flavour screens. The
flattening is visible in the measured $\alpha_s$ and is one of the category's quantitative successes.

**The boundary at seventeen.** At $N_f=17$ the coefficient is negative and the theory is not asymptotically free. The
statement is a count, not a dynamics: seventeen flavours screen more than the gluons antiscreen.

**Why the boundary is not a physical theory's boundary.** Because the boundary is computed in a theory with seventeen
massless flavours, and the world has six. The number is a consistency check on the coefficient's derivation and a
statement about the space of theories, not about QCD.

**What the meter is for.** It tells a reader which $N_f$ to use at a given scale, and it is the reason the coupling's
running is piecewise. A computation that runs across a threshold without switching $N_f$ is wrong by a few per cent,
and the error is the most common one in the category's numeric practice.

**The matching at a threshold.** The coupling is continuous across a threshold up to a computable matching
correction, and the correction is what makes the piecewise running consistent. The matching's first term is known and
the category quotes it; the rest is higher order.

## The Trace Anomaly, Derived

**The classical statement.** A scale transformation $x\mapsto e^{\lambda}x$ acts on the fields by
$G\mapsto e^{\lambda}G$ and $q\mapsto e^{3\lambda/2}q$, and the classical action is invariant when the masses are zero.
The associated current is the dilatation current, and its divergence is the trace of the energy-momentum tensor.

**The classical trace.** $\Theta^{\imath}_{\imath}=\sum_fm_f\bar q_fq_f$ classically: the trace measures the mass
terms and nothing else. In the massless limit the trace vanishes and the theory is conformally invariant.

**The quantum trace.** The regularisation introduces a scale, so the trace acquires a term proportional to the beta
function:

$$
\Theta^{\imath}_{\imath}=\frac{\beta_{g_s}}{2g_s}\sum_{a,\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
+\sum_fm_f(1+\gamma_{m_f})\bar q_fq_f .
$$

The first term is the anomaly: it is present in the massless theory and vanishes only if $b_0=0$.

**Why the coefficient is $\beta/2g_s$.** Because the trace is the response to a scale change, and the scale change acts
on the coupling through the beta function. The factor $1/2g_s$ is the normalisation of the curvature square, and it is
fixed by the same trace convention as the density's.

**What the anomaly does to the proton's mass.** The proton's mass is the matrix element of the trace in the proton
state. The quark-mass term contributes a few per cent; the anomaly term contributes the rest. So most of the proton's
mass is the energy of the gluon field, and the statement is quantitative: the lattice's decomposition attributes
roughly a third to the quark energy, a third to the gluon energy, and the remainder to the anomaly and the quark masses.

**Why it is worth stating twice.** Because it is the one place where the coefficient produces a *mass* rather than a
scale. The running produces $\Lambda$; the anomaly produces the proton's mass, and the two are the same coefficient
read in two places. That coincidence is the category's deepest statement about the origin of mass in the strong
sector, and it is the reason the trace anomaly appears in this article and not only in the gauge-identity one.

**The massless limit, honestly.** In the limit $m_f\to0$ the trace is nonzero and proportional to $b_0$. A conformal
theory would have a zero trace; QCD is not conformal at the quantum level, and the anomaly is the measure of the
failure. The statement is the same one the coefficient's sign makes: the theory has a scale because the coupling runs.

## What the Coefficient Is Not For

**It is not a confinement mechanism.** Confinement is a statement about the spectrum, and the coefficient is a
statement about the running. A theory can be asymptotically free and not confining, and the category says so.

**It is not the mass gap.** The gap is a non-perturbative quantity. The coefficient sets the scale at which the gap is
of order $\Lambda$, and it does not compute the gap's value.

**It is not the proton's mass.** The mass is the trace anomaly's matrix element, and the coefficient appears in it
through $\beta$. The two are related and not identical: the coefficient is a property of the vacuum's polarisation, the
mass is a property of a state.

**It is not a prediction of $N_c$.** The coefficient depends on $N_c$ through $C_A$ and $C_F$, so a measurement of the
coefficient constrains $N_c$ given the matter content. It does not select three.

**It is not a coupling's value.** The value is measured; the coefficient is the shape of its running. A reader who
quotes "$b_0=9$" as a prediction of the strong interaction's strength has confused a coefficient with a boundary
condition.

**What it is for, in one sentence.** Four things: to make the running a relation among measurements, to generate the
scale, to count the active flavours, and to produce the trace anomaly that gives the proton most of its mass. Each is
a statement about a number the category would not have without it.

## Checks

**The arithmetic of $b_0$.** $11-\tfrac23N_f$ gives $9$, $\tfrac{25}{3}$, $\tfrac{23}{3}$, $7$ at $N_f=3,4,5,6$. The
four values are the article's table and they are consistent with the one-loop article's computation.

**The vanishing point.** $11-\tfrac23N_f=0$ at $N_f=16.5$; the last integer with asymptotic freedom is $16$. The
category's three statements of this number agree.

**The transmutation check.** $\Lambda=\mu_0e^{-2\pi/b_0\alpha_s(\mu_0)}$ with $\alpha_s(M_Z)=0.1179$, $b_0=\tfrac{23}{3}$
gives $\Lambda$ of order $3.27\times10^{-18}$, which is the quoted value. The check is dimensional and numerical.

**The trace-anomaly check.** $\langle\Theta\rangle=(\beta/2g_s)\langle G^2\rangle+\sum m_f(1+\gamma_{m_f}) \langle\bar qq\rangle$
reproduces the lattice's mass decomposition to the accuracy of the truncation. The check is the
sum's normalisation, which is fixed by the same convention as the density's.

**The threshold check.** Each flavour changes $b_0$ by $2/3$ and each change is visible in the measured slope. The check
is the piecewise fit's consistency.

**The consistency check with the running's solution.** The integrated form
$1/\alpha_s(\mu_2)=1/\alpha_s(\mu_1)+(b_0/2\pi)\ln(\mu_2/\mu_1)$ is the beta function's integral, and differentiating
it returns the beta function. The check is one line.

**The check that the four uses are independent.** Running, scale, content and anomaly each use a different aspect of
the coefficient: its derivative, its integration constant, its flavour dependence, and its appearance in the trace.
None of the four implies another, and the article's structure is the statement that the coefficient has four
independent jobs.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $b_0$ | one-loop coefficient, $11-\tfrac23N_f$ |
| $\alpha_s$ | the strong coupling |
| $\Lambda$ | the transmuted scale |
| $N_f$ | effective flavour number |
| $\Theta^{\imath}_{\imath}$ | trace of the energy-momentum tensor |
| $\beta_{g_s}$ | the beta function |
| $\gamma_{m_f}$ | mass anomalous dimension |
| $\mu$ | renormalisation scale |

## Summary

Four uses of one coefficient: the running (a function of scale), the scale (what the running leaves), the content meter
(a count of light flavours, with the sign flip at seventeen), and the trace anomaly (most of the proton's mass). The
numbers are quoted with a scheme and an order because without them they are not comparable.

## Further Reading

- [The Coefficient at Work: The Strong Running, the Landau Pole and the Content Meter](the-coefficient-at-work-the-strong-running-the-landau-pole-and-the-content-meter.html) — the four uses worked out with the measured values.
- [Asymptotic Freedom and the Running of the Strong Coupling](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) — the running and the thresholds in full.
- [The One-Loop Coefficient of QCD](the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient.html) — where $b_0$ is computed.
- [The Trace Anomaly: The Same Coefficient Read as a Quantum Trace](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) — the fourth use in full.
- [Hadron Structure from QCD: The Bound-State Problem](hadron-structure-from-qcd-the-bound-state-problem.html) — the proton mass decomposition.
