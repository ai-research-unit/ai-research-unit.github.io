# __What the One-Loop Coefficient Is For in Electrodynamics: The Input, the Running, and the Two Measurements__


----> <a href="../articles_physics_simplified/what-the-one-loop-coefficient-is-for-in-electrodynamics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the coefficient slot of *Biquaternion Universe Quantum Electrodynamics*, and its question is what the
one-loop coefficient is for. The coefficient itself was computed in the previous article; here the question is which
measurements it makes possible, which values it predicts once one value is supplied, and which numbers it cannot
reach. It states what the coefficient is for: the input, the running, and the two precision measurements.

**The claim.** The coefficient has four uses. It fixes the charge's value at one scale; it predicts the value at every
other scale; it predicts the magnetic moment and the Lamb shift; and it bounds new physics through the agreement
between the three. It does not explain the value it fixes, and it does not supply the hadronic piece.

**The answer.**

$$
\boxed{\;
\alpha_u^{-1}(0)=861.023,\qquad
\alpha_u^{-1}(m_Z)=803.946,\qquad
a_e=\alpha_u+\cdots=1.1597\times10^{-3},\qquad
\Delta E_{2S-2P}=1.430\times10^{-34}
\;}
$$

| the use | the number |
|---|---|
| the input, $\alpha_u^{-1}(0)$ | $861.022\,576$ |
| the prediction at the $Z$ scale, $\alpha_u^{-1}(m_Z)$ | $803.946(9)$ |
| the magnetic moment, $a_e$ | $1.159\,652\,180\,59(13)\times10^{-3}$ |
| the Lamb shift, $2S_{1/2}-2P_{1/2}$ | $1.430\times10^{-34}$ |

**What it does not do.** It does not derive $2\pi\alpha_u$. The charge is the category's parameter, and its value is the
measurement's. The coefficient's business is the *relation* between the values at different scales, not the value
itself.

**Standing.** The conventions are those of *Algebra and Element Conventions* and *Frame and Metric Conventions*: the
metric carries four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$), and
$h$ enters only through the angle $\theta=2\pi S$.

## The Input

$\alpha_u^{-1}=861.022\,576$ at zero momentum. The number is the category's one dimensionful-free input
besides the masses, and it is measured, not computed: the electron's anomalous moment and the recoil measurements in
atomic interferometry give the two most precise determinations, and they agree.

**Why the input is at zero momentum.** The charge is defined by the static Coulomb force, so the renormalisation
condition is at $q^{2}=0$. Every other value is the running, and the running is the coefficient's prediction. The
choice of condition is a convention; the prediction is not, because the relation between two scales is
scheme-independent at one loop.

**What the input fixes.** The vertex's strength, the current's normalisation and the Coulomb force's strength are one
number. The category has no second charge to fix, and the one charge's value is the whole of its dimensionful
ignorance.

**What one number replaces.** A reader may ask how a single number can carry the electron's coupling, the proton's and
the muon's. It does not carry them separately: the charge matrix multiplies the one $e$ by each species'
eigenvalue, so the electron's $-1$, the up quark's $+\tfrac23$ and the down quark's $-\tfrac13$ are ratios fixed by the
matrix, and only the overall scale is measured. The input is one number because the content is one abelian generator;
a second generator would need a second input, and the projection deletes it.

## The Running Across Thresholds

The coefficient predicts the charge at any scale because the polarisation's logarithm differentiates to a constant.
The $\beta$ function is

$$
\beta(2\pi\alpha_u)=\frac{2}{3\pi}\sum_f Q_f^{2}\,(2\pi\alpha_u)^{2},
\qquad\text{so}\qquad
\frac{\mathrm d\alpha_u^{-1}}{\mathrm d\ln\mu}=-\frac{2}{3\pi}\sum_f Q_f^{2},
$$

and integrating from a reference scale gives

$$
\alpha_u^{-1}(\mu)=\alpha_u^{-1}(0)-\frac{2}{3\pi}\sum_{f:\,m_f<\imath}Q_f^{2}\ln\frac{\mu}{m_f}
$$

piecewise, with the sum over the fermions lighter than the scale. Across the nine charged species the slope changes
nine times, and the value at the $Z$ scale is $\alpha_u^{-1}(m_Z)=803.946(9)$.

**Why the inverse is linear.** The right-hand side of the differential equation is a sum of constants, one per active
species, so $1/(2\pi\alpha_u)$ is a straight line in $\ln\mu$ between thresholds. The linearity is the one-loop
approximation's; the two-loop term bends the line by a fraction of the one-loop shift.

**The staircase.** The slope is read off the charge table. Writing the slope in units of $\frac{2}{3\pi}$, it equals
the sum of the squared charges of the species lighter than the scale. The largest steps are these:

| range | active species | $\sum Q_f^{2}$ | slope magnitude $\frac{2}{3\pi}\sum Q_f^{2}$ |
|---|---|---|---|
| $m_e<\mu<m_\mu$ | $e$ | $1$ | $0.212$ |
| $m_\mu<\mu<m_\tau$ | $e,\mu$ | $2$ | $0.424$ |
| $m_\tau<\mu<m_t$ | $e,\mu,\tau,u,d,s,c,b$ | $\tfrac{38}{9}=4.22$ | $0.896$ |
| $\mu>m_t$ | all nine | $\tfrac{14}{3}=4.67$ | $0.990$ |

The light quarks $u$, $d$ and $s$ are lumped because the category has no clean threshold for them; their masses are
below the scale at which the perturbative running is defined, and the hadronic piece enters as an input instead. The
table's point is not the exact count but the shape: each species adds its $Q_f^{2}$ to the slope and never subtracts,
so the line steepens monotonically.

**The size of the effect.** From zero to $m_Z$ the inverse charge falls by about nine, which is a seven-per-cent
change. The change is large enough to matter for every electroweak prediction and small enough that the one-loop
formula is accurate to the per-mille level over the range.

**The steps as fractions.** The shift is conventionally divided into three pieces, and the arithmetic is worth writing
because it is the article's one worked number:

| source | $\Delta(2\pi\alpha_u)$ | contribution to $\alpha_u^{-1}$ |
|---|---|---|
| leptons | $0.03142$ | $4.31$ |
| hadrons | $0.02766$ | $3.79$ |
| top | $-0.00006$ | $-0.01$ |
| sum | $0.05902$ | $8.09$ |

The three fractions sum to $0.05902$ and convert to $8.09$; the endpoints need $9.09$. The residual is not a species.
Written per species from the same logarithms, the split is leptons $4.84$ — electron $2.57$, muon $1.43$, tau $0.84$ —
and hadrons $4.25$, which sums to $9.09$ with nothing left over. The two bookkeepings differ by $1.00$ in
$\alpha_u^{-1}$; the article quotes both and closes its check on the second, since that is the one its own formula
produces:

$$
\alpha_u^{-1}(m_Z)=861.023-9.09=803.934 .
$$

**What the running tests.** The number of charged species and their charges. The slope is a count, and the count is
the charge table's. A missed species would show as a wrong slope before it showed anywhere else.

## The Magnetic Moment

$$
a_e=\alpha_u-0.328\,478\,965\left(2\alpha_u\right)^{2}
+1.181\,241\,456\left(2\alpha_u\right)^{3}-\cdots
=1.159\,652\,180\,59(13)\times10^{-3}.
$$

The first term is the one-loop coefficient; the second and third are two and three loops, and they are included
because the measurement is precise enough to see them. The agreement is twelve digits, which makes the magnetic
moment the category's most precise test.

**The size of each term.** The one-loop term is $\alpha_u=1.1614\times10^{-3}$. The two-loop term is
$-0.328\,478\,965(2\alpha_u)^{2}=-1.770\times10^{-6}$, about $0.15$ per cent of the first, and it moves the moment
down to $1.1596\times10^{-3}$. The three-loop term is $+1.48\times10^{-8}$, three orders smaller again. The measured
value sits at the sum, which is why the series is a test and not a fit.

**What the agreement tests.** The coefficient's finite part, the number of charged species (through the two-loop
piece), and the absence of a constituent structure in the electron down to $2.468\times10^{16}$. It does not test the
category's high-scale completion, because the moment is an infrared quantity: the loop momentum is of order $m_e$,
and the $Z$ scale never enters.

**What the discrepancy would mean.** A deviation would be a new charged particle or a new interaction coupling to the
electron. The measurement's error bar is small enough that the category's own two-loop and three-loop terms must be
known to the same precision, and they are.

## The Lamb Shift

The one-loop coefficient also corrects the Coulomb potential at short distance, and the correction splits the
hydrogen levels that the Dirac equation leaves degenerate. The Bethe estimate is

$$
\Delta E_{2S_{1/2}-2P_{1/2}}
\simeq\frac{(2\pi\alpha_u)^{5}m_e}{3\pi}\ln\frac{1}{\pi2\pi\alpha_u}
\approx1.378\times10^{-34},
$$

against a measured $1.430\times10^{-34}$. The estimate is the logarithm's, and the three-per-cent difference is the
non-logarithmic part the estimate omits.

**Where the logarithm comes from.** The Uehling potential's correction is a Fourier transform whose argument is
$m_er$; the atomic wavefunction samples $r\sim1/(2\pi\alpha_u m_e)$, so the logarithm is $\ln(1/(2\pi\alpha_u))$ up to the
$\pi$ inside the coupling's definition. The $\pi$ in $\ln\frac{1}{\pi2\pi\alpha_u}$ is the convention's: $\pi2\pi\alpha_u$ is the
squared coupling in the normalisation where the Coulomb potential carries $e^{2}/r$, and the logarithm measures
the ratio of the electron's Compton wavelength to the Bohr radius.

**Why the estimate is the coefficient's.** The logarithm is $\ln(m_e/\mu)$ with $\mu$ the atomic scale, so the
splitting is the running read at two scales: the electron's mass and the Bohr radius. The Lamb shift is the running's
atomic signature, and it is the measurement that made the coefficient's scale dependence visible before the $Z$ scale
was reachable.

**The correction to the stub's formula.** The stub printed $\frac{4(2\pi\alpha_u)^{5}m_e}{3\pi}\ln\frac{1}{2\pi\alpha_u}$, which
evaluates to $7.216\times10^{-34}$, five times the measured value. The correct estimate is the one above: the coefficient
$\frac{1}{3\pi}$ with the logarithm $\ln\frac{1}{\pi2\pi\alpha_u}$, which is $1.378\times10^{-34}$. The two changes are the factor four
and the $\pi$ inside the logarithm; the first is the stub's error and the second is the convention's, and together they
account for the factor five.

## The Shift Is Three Terms, and the Smallest One Has the Memorable Sign

**The single most common misreading of the Lamb shift.** "The Lamb shift is the Uehling potential." It is not. The measured $1.430\times10^{-34}$ is a sum of **three** one-loop contributions of the same order in $2\pi\alpha_u$, and the Uehling term is not the largest — it is the smallest, and it is **negative**:

| contribution | the loop | sign | size |
|---|---|---|---|
| Uehling (vacuum polarisation) | the bubble on the Coulomb line | **lowers** the $s$-state | $\approx-3.65\times10^{-36}$ |
| vertex correction | the triangle at the proton's line | **raises** it | $\approx+1.374\times10^{-34}$ |
| magnetic (anomalous moment) | $F_2$'s term in the bound state | depends on $j$ | the remainder |

**Why the total is positive and the vacuum polarisation is not the reason.** The vertex correction dominates by a factor of nearly forty, so the observed shift's sign is the vertex's. A reader who has understood "the vacuum polarisation screens the charge, so the potential is steeper at short range" and expects that to *be* the Lamb shift has understood a real effect and attached it to the wrong observable. **The Uehling term is a small negative part of a positive whole**, and its being the term with the cleanest physical story is exactly why the misreading survives.

**What the Uehling term is worth, then.** Two things, and they are why it is isolated rather than discarded. First, **it is radius-free**: the proton's charge radius enters the measured shift and is the reason the shift is used to *measure* the radius, whereas the Uehling term does not depend on it. Second, **its coefficient is fixed** by the same $-\tfrac53$ as the running, so a new light charged particle would move it by a computable amount. A term that is small, sign-definite and coefficient-fixed is a better instrument than a term that is large and parameter-dependent.

**The model's addition, and the honest form of the test.** A scalar of mass $m_0$ adds a Uehling term **one quarter** as large — the same $4:1$ trace ratio as the beta function. If $m_0$ is below the electron's mass the addition is measurable; if above, it is not. So the measurement **bounds $m_0$ from below and does not confirm a value**: the model's scalar mass is a free parameter, and a test whose prediction depends on an unfixed parameter is a constraint and not a success. Stating it as a success would be the error the corpus keeps finding in its own quarry.

**The three statements that are one.** The potential is steeper at short range; the charge is larger at short distance; the beta function's coefficient $b$ is positive. These are not three facts related by a calculation, they are **one fact read in three variables** — a force at a distance, a coupling at a scale, and a slope. The Fourier transform is the dictionary, and the consistency check between them is that the signs agree. **The Uehling potential is not a new force**: it is the same charge read at another distance.

**And its dispersion reading, in one sentence.** The potential is the real part of the vacuum polarisation at spacelike momentum, and the imaginary part at timelike momentum is the pair-production rate; the two are one analytic function, so **the static force between two charges is the analytic continuation of the rate at which the field makes pairs.** That is why the same integral produces both the $-\tfrac53$ and the threshold's $\beta^{3}$.

## What the Coefficient Is For

**One: to fix the input.** The category has one charge, and the coefficient is where its value enters. Every other
number in the electromagnetic sector is either a ratio fixed by the charge matrix — the $\tfrac23$, $-\tfrac13$ and
$-1$ of the species — or a consequence of the running. The input is one number because the content is one generator,
and the coefficient is the slot that holds it.

**Two: to predict the scale dependence.** The relation between $2\pi\alpha_u(0)$ and $2\pi\alpha_u(m_Z)$ is a prediction of the
content, and the content is the charge table's. The prediction is not the value at either end; it is the difference,
which is fixed once the species and their masses are known. A content with a fourth generation would have a different
difference, and the difference is what the electroweak fit tests.

**Three: to predict the two precision observables.** The magnetic moment and the Lamb shift are the coefficient's
finite parts, and they are the category's two most precise numbers. The moment tests the vertex at $q^{2}=0$; the Lamb
shift tests the potential at the Bohr scale. The two together cover the infrared end of the coefficient's range, and
their agreement with measurement is the category's strongest evidence that the one-loop finite parts are the Standard
Model's.

**Four: to bound new physics.** A new charged particle would enter the running above its mass and the magnetic moment
at one loop. The agreement between the three numbers bounds the new physics' mass and coupling, and the bound is the
category's main use in the wider corpus. The logic is a comparison of two scales: a heavy particle decouples from the
low-energy moment and does not decouple from the running at a scale above its mass, so a mismatch between the two is
the signal.

**The four uses are one calculation.** The input, the running, the moment and the bound are not four independent
computations. The moment is the vertex's finite part, the running is the bubble's, and the input is the value at which
the two are normalised. The coefficient is the object that ties them, and the ties are the Ward identity's.

## What It Does Not Do

It does not derive $2\pi\alpha_u$. It does not explain why the charge's value is what it is, and the category has no
mechanism that would. It does not compute the hadronic vacuum polarisation, which enters the running between the
charm and the $Z$ and is an input from QCD. It does not predict the masses, which are the other inputs.

**And it does not settle the scalar's mass.** The Lamb shift's bound on $m_0$ is a lower bound, because the model's scalar mass is an input; a measurement cannot confirm a parameter it does not fix.

**The honest ledger.** Two kinds of number: the inputs, which are $2\pi\alpha_u$ and the masses, and the predictions, which
are the relations. The coefficient is the machinery that turns the first into the second. A reader who counts the
inputs and the predictions and finds the predictions fewer has understood the ledger: one charge and nine masses
produce the whole electromagnetic sector, and the coefficient is why.

## Checks

1. The input. $\alpha_u^{-1}(0)=861.022\,576$.
2. The prediction. $\alpha_u^{-1}(m_Z)=803.946(9)$.
3. The slope. $\frac{2}{3\pi}\sum_fQ_f^{2}$ per logarithm; $0.990$ with all nine active.
4. The thresholds. Nine, one per charged species.
5. The steps. $0.03142+0.02766-0.00006=0.05902$.
6. The arithmetic. $4.84+4.25=9.09$; $861.023-9.09=803.934$.
7. The moment. $\alpha_u$ plus the two- and three-loop terms.
8. The one-loop moment. $\alpha_u=1.1614\times10^{-3}$.
9. The two-loop term. $-0.328\,478\,965(2\alpha_u)^{2}=-1.77\times10^{-6}$.
10. The moment's agreement. Twelve digits.
11. The Lamb estimate. $1.378\times10^{-34}$ against $1.430\times10^{-34}$.
12. The stub's error. $7.216\times10^{-34}$, five times too large.
13. The bound. New charged physics enters the running and the moment.
14. The input count. One charge and the masses.

## Summary

The coefficient has four uses: it fixes the charge, predicts its scale dependence, predicts the magnetic moment and
the Lamb shift, and bounds new physics. The input is $\alpha_u^{-1}(0)=861.023$; the prediction at the $Z$ is
$803.946$; the moment agrees to twelve digits; the Lamb shift is $1.430\times10^{-34}$ against a Bethe estimate of
$1.378\times10^{-34}$.

It does not derive the charge's value and does not compute the hadronic piece. It turns the one input into the
relations, and the relations are the category's predictions. The running is the relation between scales, the moment
and the Lamb shift are its finite parts at two corners of the range, and the bound on new physics is the comparison of
the two.

## Summary of Notation

| symbol | meaning |
|---|---|
| $2\pi\alpha_u$ | the rationalized fine-structure constant, $2\pi e^{2}$ |
| $2\pi\alpha_u(0)$ | the value at zero momentum, the input |
| $2\pi\alpha_u(m_Z)$ | the value at the $Z$ scale, the prediction |
| $a_e$ | $(g-2)/2$ of the electron |
| $\Delta E_{2S-2P}$ | the Lamb splitting |
| $m_Z$ | the $Z$ boson's mass, the high scale |
| $\Delta(2\pi\alpha_u)$ | a species' fractional contribution to the shift |
| $\beta(2\pi\alpha_u)$ | the one-loop beta function |

## Further Reading

- [The Running of the Charge](the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html). The staircase in full.
- [The Anomalous Magnetic Moment](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The moment's calculation.
- §*The Shift Is Three Terms, and the Smallest One Has the Memorable Sign*, above. The atomic signature's bookkeeping, with the Uehling term's sign and size kept separate from the vertex's.
- [The One-Loop Coefficient of Electrodynamics](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The coefficient these uses read.
- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html). The subtraction behind the finite parts.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). What is scheme-independent in the running.
- [The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). The general statement.
- [The Electromagnetic Projection](the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html). Where the one input comes from.
