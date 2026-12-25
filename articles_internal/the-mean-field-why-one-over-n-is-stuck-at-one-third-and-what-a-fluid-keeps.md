# __The Mean Field: $1/N$ at Fixed $g^{2}N$, Why the Dial Is Stuck at One Third, and What a Fluid Keeps__


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Internal working note. No menu links it and no sitemap lists it. Companion to *The Approximations of the Standard
Model*, whose row 6 this note expands, and to *Mean Field: The Large-$N$ Corner and the Fluid That Comes Out*, whose
argument it tests against numbers.

## Introduction

**The subject.** The sixth corner, the mean-field limit, $1/N\to0$ at fixed $g^{2}N$, with the gradient scaled so that the fluid limit is
finite. It is the only corner of the seven whose expansion parameter is not small, and the only one whose value no
experiment can change.

**The claim.** Three statements, and the corpus makes the first two.

1. The large-$N$ limit turns a quantum field into a fluid: density, velocity and phase, with continuity exact,
   Euler once the quantum potential is dropped, and the circulation quantised.
2. Its expansion parameter is $1/N=1/3$ for colour, which is not small.
3. Because $N$ is a fact about the group and not a parameter, $1/3$ is not an error bar that a better calculation
   could shrink. It is a fixed misstatement that the corner makes on purpose, and the corner is used for structure
   and never for precision.

**The answer.**

$$
\boxed{\;N=3,\qquad \frac{1}{N}=0.333,\qquad \frac{1}{N^{2}}=0.111;\qquad \text{the series ratio is } \frac{1}{3},\ \text{not a small number}\;}
$$

**Why a note is needed.** The archive states that $1/N=1/3$ "is not an error bar but a warning", and it does not say
what the warning costs. This note costs it, three ways: by summing the series the corner truncates, §7.2; by
comparing the corner's predictions with the measured hadron numbers, §8; and by separating what a large-$N$ statement
can be used for from what it cannot, §9.

**The plan.** §1 fixes the two coordinates. §2 explains why $N$ is not a parameter. §3 derives the counting. §4 is
what the counting predicts. §5 is the fluid. §6 is what the fluid cannot do. §7 is the value $1/3$ and what it costs.
§8 is thirteen worked examples. §9 is the mirror above $M_{VR}$. §10 is the checks.

## 1. Two coordinates, one corner

### 1.1 The two moves

The corner moves two things at once, and the archive's opening sentence says so:

$$
\frac{1}{N}\to0\quad\text{at fixed }\lambda:=g^{2}N,\qquad\text{and}\qquad \nabla\to0\ \text{with the gradient scaled}.
$$

**Why both.** $1/N$ truncates the interactions: the leading term is the mean field and the next term is the
fluctuation. The gradient truncates the derivatives: the leading term is local and the next term carries the quantum
potential. A reader who takes one and quotes the other's error has quoted the wrong number, and the two errors are of
different kinds, §7.

### 1.2 The endpoint

Both coordinates end at zero. The endpoint is the side of the ratio named small, so the corner sits beside the other
six in the note's convention, and no reciprocal is needed.

**What the endpoint is not.** It is not $N\to1$, and it is not $N\to$ a measured value. $N=3$ is where the theory
lives; $N\to\infty$ is where the expansion is defined. The corner is a limit *away* from the theory's own value, and
that is the structural difference from every other corner of the seven.

### 1.3 The value, printed

| quantity | value |
|---|---|
| $N$ for colour | $3$ |
| $1/N$ | $0.333$ |
| $1/N^{2}$ | $0.111$ |
| $N$ for weak isospin | $2$ |
| $1/N$ for weak isospin | $0.500$ |

**The second row is the corner's whole problem.** For colour the expansion parameter is one third; for weak isospin
it is one half. Neither is small, and the electroweak sector's version of the corner is never used for that reason.

## 2. Why $N$ is not a parameter

### 2.1 The distinction the note draws

The note's rule: a coordinate's theory-side quantity is never one of the nineteen. $\Lambda$ is not a parameter,
$4\pi$ is not a parameter, and $N=3$ is a fact about the group.

**Three kinds of number**, and they behave differently.

| kind | example | can a process change it? | does it make an error bar? |
|---|---|---|---|
| a parameter | $\alpha_s$, $m_t$, $\theta_W$ | no, but a measurement fixes it | yes: a value with an uncertainty |
| a mathematical constant | $4\pi$, $\pi^{2}$ | no | no: exact by definition |
| a fact about the group | $N=3$, $C_A=3$, $T_F=1/2$ | no | no: fixed, and not improvable |

**$N$ is in the third row.** It is not measured, it does not run, and no experiment can move it. That is what "the
dial is stuck" means, and it is a statement about the kind of number, not about the difficulty of the measurement.

### 2.2 The contrast with $\alpha_s$

$\alpha_s$ is a parameter. It has a measured value at every scale, it runs, and two experiments at two scales read
two numbers. A calculation quoted with an $\alpha_s$ error can be improved by measuring $\alpha_s$ better.

$1/N$ cannot be improved by any measurement, because there is nothing to measure: $N=3$ is the dimension of the
fundamental representation of $\mathrm{SU}(3)$, and it is the same in every experiment ever performed.

**The comparison in one line.** $\alpha_s(M_Z)=0.118$ is a reading; $N=3$ is a definition.

### 2.3 The near-miss: $1/N_f$ is not a coordinate

The note refuses $1/N_f\to0$, and the reason sharpens what a coordinate is. $N_f=6$ is content, because the fermion
rows carry a sum over $f$ and the range of that sum is not something a calculation may move.

**The test.** Does the row contain an explicit sum whose upper limit is the number? For $N_f$ it does. For $N_c$ it
does not: the colour indices are contracted inside each row, and their dimension is a property of the algebra.

**So $1/N_c$ is a formal deformation of the group that leaves the forty-nine rows in place, while $1/N_f$ is a change
of content.** The first is a coordinate; the second is a case.

### 2.4 The one place the dial can be turned

No experiment changes $N$, but a lattice computation can. Quenched lattice studies at $N=2$ through $N=8$ exist, and
they test the scaling laws of §3: the planar weight $N^{2}$, the meson width $1/N$, the baryon mass $N$. They cannot
reach $N=\infty$, but they can check that the coefficients are stable as $N$ grows, which is the only direct test the
corner has.

**The honest statement.** The dial is stuck in nature, and it is turned only in a simulation. That is why the
corner's predictions are checked against $N=3$ data with a $1/3$ error rather than extrapolated from large $N$.

## 3. The counting, derived

### 3.1 The weight of a diagram

Work in the normalization where the gauge action is $(1/4g^{2})\int\mathrm{tr}\,F^{2}$, so a propagator carries
$g^{2}$ and a vertex carries $1/g^{2}$. Draw the diagram in the double-line notation, where each gluon is a pair of
colour lines. Let $V$ be the number of vertices, $E$ the number of propagators, $F$ the number of closed colour
loops, and $L$ the number of loops.

**The colour weight.** Each closed colour loop gives a factor $N$, so the diagram carries $N_{F}$. The coupling gives
$(g^{2})^{E}(1/g^{2})^{V}$. Together,

$$
\text{weight}=N_{F}g^{2E-2V}.
$$

**Euler.** For a diagram drawn on a closed surface of genus $g$, $V-E+F=2-2g$, so $F=2-2g-V+E$ and

$$
\text{weight}=N^{2-2g}\left(g^{2}N\right)^{E-V}=N^{2-2g}\,\lambda^{E-V}.
$$

**The result.** With $\lambda$ fixed, a diagram of genus $g$ scales as

$$
N^{2-2g}.
$$

Planar diagrams ($g=0$) scale as $N^{2}$; the torus as $N^{0}$; the double torus as $N^{-2}$. The limit $N\to\infty$
therefore keeps the planar diagrams and discards the rest.

**The genus expansion.** Summing the surfaces,

$$
\mathcal{A}=\sum_{g\ge0}N^{2-2g}\,\mathcal{A}_{g}(\lambda),
$$

which is a series in $1/N^{2}$, not in $1/N$. That is the first structural fact: the large-$N$ expansion of a pure
gauge theory has no odd powers.

### 3.2 The three consequences

**Mesons.** A meson two-point function has two external quark legs, so the exponent shifts by $-1$: the planar
contribution scales as $N^{1}$, the decay constant as $\sqrt{N}$, the three-meson vertex as $N^{-1/2}$, and the
width as

$$
\Gamma\sim\frac{1}{N}.
$$

**Baryons.** A baryon is made of $N$ quarks, so its mass scales as $N$ and its size as $N^{1/3}$, because $N$ quarks
in a volume $r^{3}$ at fixed density give $r\propto N^{1/3}$.

**Glueballs.** Two-point functions of gluonic operators scale as $N^{0}$ for the mass and $N^{-1}$ for the width.

**The one-line summary.** Masses: mesons $N^{0}$, baryons $N^{1}$, glueballs $N^{0}$. Widths: everything $1/N$.

### 3.3 The 't Hooft coupling, numerically

$$
\lambda=4\pi\alpha_s N.
$$

At $M_Z$ with $\alpha_s=0.118$ and $N=3$,

$$
\lambda=4\pi\times0.118\times3=4.44.
$$

At $3.2676\times10^{-20}$ with $\alpha_s=0.45$ it is $17.0$.

**Why this matters.** The large-$N$ limit is taken at fixed $\lambda$, so $\alpha_s$ must go to zero as $1/N$. At
$N=3$ the coupling is not small, so the planar series is a series in $\lambda$ at $\lambda=4.4$, which is not a
small parameter either. **The corner truncates two series and neither is controlled.**

## 4. What the counting predicts

### 4.1 The four predictions

| prediction | the law | the measured number at $N=3$ | verdict |
|---|---|---|---|
| meson width | $\Gamma/M\sim1/N$ | $\rho$: $0.192$ | same order, coefficient $0.58$ |
| baryon mass | $M\sim N$ | $938/3=1.0228\times10^{-20}$ | natural, and it defines the constituent mass |
| baryon size | $r\sim N^{1/3}$ | $2.0758\times10^{19}$ | a scaling law, not a number |
| $\eta'$ mass | Witten–Veneziano | $2.8134\times10^{-20}$ against $958$ | $10\%$ low |
| glueball width | $\Gamma\sim1/N$ | not measured | untested |

**The table's shape is the section's point.** Every entry is a statement about the order of a quantity, and no entry
is a prediction of a number to a stated accuracy.

### 4.2 The meson widths, in detail

The rule is $\Gamma\sim\lambda_{\mathrm{eff}}/N$ times the mass, with an unknown coefficient. For the vector mesons:

| meson | mass | width | $\Gamma/M$ | comment |
|---|---|---|---|---|
| $\rho$ | $2.5332\times10^{-20}$ | $4.872\times10^{-21}$ | $0.192$ | the clean case: strong, OZI-allowed |
| $K^{*}$ | $2.9261\times10^{-20}$ | $1.6501\times10^{-21}$ | $0.0564$ | suppressed by phase space |
| $\omega$ | $2.5574\times10^{-20}$ | $2.7742\times10^{-22}$ | $0.0108$ | OZI-suppressed |
| $\phi$ | $3.3312\times10^{-20}$ | $1.3884\times10^{-22}$ | $0.00417$ | OZI-suppressed twice |

**Read the spread.** Four mesons, four ratios, spanning a factor forty-six. The $1/N$ rule says all four are of
order one third with coefficients of order one. It is right about the order and silent about the coefficient, and the
coefficient is what distinguishes the four.

**The $\rho$ is the clean case.** Its width is strong, OZI-allowed, and two-body, so the coefficient is the
$1/N$ rule's best estimate: $0.192/0.333=0.58$. A $1/N$ prediction with a $0.58$ coefficient is a scaling law, not a
number.

### 4.3 The baryon mass, and the constituent quark

The rule $M_{\mathrm{baryon}}\sim N$ gives, at $N=3$,

$$
\frac{M_{p}}{3}=\frac{938.272}{3}=1.0221\times10^{-20}.
$$

That number is the constituent quark mass, the one the quark model uses, and it is the reason the model works: the
baryon is three quarks whose masses are one third of the baryon's, up to binding.

**The check.** The constituent mass extracted from the magnetic moments is about $1.0979\times10^{-20}$; the one from
the baryon spectrum is about $9.8028\times10^{-21}$. Both are within ten per cent of $1.0228\times10^{-20}$, which is the
accuracy the $1/N$ rule can claim.

### 4.4 The $\eta'$ and the anomaly

The Witten–Veneziano relation is the corner's one quantitative success:

$$
m_{\eta'}^{2}=\frac{2N_{f}}{f_{\pi}^{2}}\,\chi_{\mathrm{top}}.
$$

With $N_f=3$, $f_{\pi}=3.0127\times10^{-21}$ and $\chi_{\mathrm{top}}=(5.8817\times10^{-21})^{4}=1.197\times10^{-81}$,

$$
m_{\eta'}^{2}=\frac{6\times1.05\times10^{-3}}{8.501\times10^{-3}}=7.9118\times10^{-40},
\qquad m_{\eta'}=2.8134\times10^{-20},
$$

against the measured $3.1297\times10^{-20}$. **The ten-per-cent deficit is a $1/N$ correction**, and the relation is
the cleanest example of a non-perturbative mass computed from a perturbative anomaly plus a topological
susceptibility.

### 4.5 What the counting does not predict

The counting does not give the coefficient of any of these laws. It says which diagrams are leading, and it is
silent about their values. That is why the corner is used to organise a calculation and not to replace one.

## 5. The fluid

### 5.1 The amplitude–phase split

Write the field as

$$
\Xi=\sqrt{\rho}\,e^{\,iS2\pi}.
$$

The substitution is exact. The real part of the wave equation gives

$$
u_{\nu}\partial_{\nu}u_{\mu}=\partial_{\mu}\left(-\frac{1}{8\pi^{2}m^{2}}\frac{\Box\sqrt{\rho}}{\sqrt{\rho}}\right),
$$

which is Euler's equation with an extra term: the quantum potential. The imaginary part gives

$$
\partial_{\mu}\left(\rho\,u_{\mu}\right)=0,
$$

which is continuity, exact.

### 5.2 The five variables

Dropping the quantum potential leaves a closed system for five variables per point: the density, the three velocity
components, and the phase. With the spin density carried, the count is eight.

**Against a field's infinity.** A field has a value and a conjugate momentum at every point of space, so its
description is infinite-dimensional. The fluid has five functions of three coordinates. That reduction is the
corner's content, and it is also its cost, §6.

### 5.3 The equations

$$
\dot{\rho}+\nabla\cdot\left(\rho\mathbf{u}\right)=0,\qquad
\dot{\mathbf{u}}+\left(\mathbf{u}\cdot\nabla\right)\mathbf{u}=-\frac{\nabla p}{\rho}-\frac{\nabla V}{m},
\qquad
\mathbf{u}=\frac{\nabla S}{m}.
$$

**The equation of state must be supplied.** This is the corner's structural peculiarity: it deletes one term (the
quantum potential) and it must add one (the pressure). No row of the forty-nine contains the equation of state,
because the pressure summarises the interactions of the constituents whose mean field this is.

### 5.4 The quantised circulation

The velocity is a gradient, so around a nodal line

$$
\oint\mathbf{u}\cdot d\mathbf{l}=\frac{h}{m}\,n,\qquad n\in\mathbb{Z}.
$$

**Why it survives.** The circulation is a topological statement about the phase, and the phase is retained. The
corner drops the quantum potential and keeps the phase's winding, which is why a quantum number emerges from a
classical-looking system.

**The number for helium.** With $m_{4}=1.2182\times10^{-19}$,

$$
\frac{1}{m_{4}}=8.2088\times10^{18},
$$

which is the measured circulation quantum of superfluid $^{4}$He to four figures. **The corner's one exact number is
a topological one.**

## 6. What the fluid cannot do

**No interference.** Two packets with a definite phase relation need two branches of the velocity field, and the
corner has one. The quantum potential, dropped at §5.1, is exactly the term that would produce the fringes.

**No discrete spectrum.** A fluid has a continuum of states and no eigenvalues. Every quantised level — the hydrogen
spectrum, the oscillator, the hadron masses — is outside. The quantised circulation is the exception that proves the
rule: it is topological and not spectral.

**No tunnelling.** A fluid cannot cross a barrier it does not have the energy for, because the velocity field is
real.

**No fluctuations.** The $1/N$ correction is the fluctuation, and the corner is the leading term. Correlations,
variance and every stochastic effect are in the next order.

**No interference, stated as a structural fact.** The four failures are one failure. Every one of them needs a
quantity that is not a function of the local density and velocity, and the corner has only those.

## 7. One third, and what it costs

### 7.1 The series ratio

The corner truncates a series in $1/N$:

$$
\mathcal{A}=\mathcal{A}_{0}\left(1+c_{1}\frac{1}{N}+c_{2}\frac{1}{N^{2}}+\cdots\right).
$$

At $N=3$ the ratio of successive terms is at best $1/3$, and with coefficients of order one it is $1/3$.

**The sum, if the series were geometric.** $1+1/3+1/9+\cdots=1.5$. The truncation at leading order is therefore
wrong by up to $50\%$ if the coefficients are all one, and the next order is wrong by $11\%$.

**The comparison with the loop expansion.** At $M_Z$, $\alpha_s/\pi=0.0375$, so the same geometric sum is
$1/(1-0.0375)=1.039$: a $3.9\%$ correction. The loop expansion's truncation is eleven times tighter than the $1/N$
expansion's, at the point where both are used.

| expansion | parameter | geometric sum | leading-order error |
|---|---|---|---|
| loops, QCD | $\alpha_s/\pi=0.0375$ | $1.039$ | $3.9\%$ |
| loops, QED | $2\alpha_u=0.0023$ | $1.0023$ | $0.23\%$ |
| adiabatic | $\varepsilon_{\mathrm{ad}}=(2\pi Z\alpha_u)^{2}$ or $1/n$ | $1+\varepsilon_{\mathrm{ad}}$ | $\varepsilon_{\mathrm{ad}}$ |
| derivative cut | $(p/\Lambda)^{2}$ | $1+(p/\Lambda)^{2}$ | $(p/\Lambda)^{2}$ |
| mean field | $1/N=0.333$ | $1.5$ | $50\%$ |

**The table is the note's budget in one display.** The mean field is the only row whose leading-order error is not a
small number, and it is the only row whose parameter cannot be measured.

### 7.2 Why it is a warning and not an error bar

**An error bar needs three things**: a first neglected term, a size, and a promise that the next order is smaller.
The mean field has the first and the second and not the third.

**The test.** Does the expansion improve with order? For $\alpha_s$ it does, because the next term is smaller by
$0.0375$. For $1/N$ it does not, because $N$ is fixed and the ratio is always $1/3$.

**The consequence.** A number quoted with a $1/N$ "error" of $33\%$ invites the reader to compute the next order and
shrink it. The next order is $11\%$, the one after $3.7\%$, and the series converges to a value that is $50\%$ away
from the leading term. **The correct reading is not "plus or minus 33 per cent" but "the leading term is not the
answer and the expansion does not tell you how far it is".**

### 7.3 What can be said instead

**Order statements.** Which operators are leading, which are suppressed, why the meson spectrum is narrow, why the
baryon is heavy and large. These are exact statements about the counting and they do not need $N$ to be large.

**Ratios.** A ratio of two quantities with the same $N$-scaling is predicted with the $1/N$ error cancelling at
leading order. That is the corner's most useful form.

**The topological numbers.** $h/m$ and the anomaly coefficients are exact and do not carry the $1/N$ error.

## 8. Thirteen worked examples

### 8.1 The $\rho$ meson width

$\Gamma_{\rho}=4.872\times10^{-21}$, $M_{\rho}=2.5332\times10^{-20}$:

$$
\frac{\Gamma}{M}=0.192,\qquad \frac{1}{N}=0.333,\qquad \text{coefficient}=0.58.
$$

**The example fixes the corner's calibration**: the $1/N$ law is right about the order and needs a coefficient of
order one.

### 8.2 The $\eta'$ mass

The Witten–Veneziano relation gives $2.8134\times10^{-20}$ against $957.8$ measured, a $10\%$ deficit. **The example is
the corner's best quantitative success**, and its error is the $1/N$ correction it cannot compute.

### 8.3 The baryon mass and the constituent quark

$M_p/3=1.0221\times10^{-20}$, against a constituent mass of $300$ to $1.0979\times10^{-20}$ from two independent
extractions. **The example proves the $N$-scaling is visible at $N=3$**, not only as a formal limit.

### 8.4 The baryon size

The scaling $r\propto N^{1/3}$ says that going from $N=3$ to $N=4$ grows the radius by

$$
\left(\frac{4}{3}\right)^{1/3}=1.10,
$$

a ten-per-cent effect. Lattice studies at $N=4$ to $6$ see the growth. **The example proves the scaling law is
testable away from $N=3$**, which is the only sense in which the dial can be turned.

### 8.5 The 't Hooft coupling at $M_Z$

$\lambda=4\pi\alpha_sN=4.44$. At $3.2676\times10^{-20}$, $17.0$. **The example proves the large-$N$ limit is taken at a
coupling that is not small**, so the planar series is not controlled either.

### 8.6 A Bose–Einstein condensate of $N$ atoms

For $N=10^{4}$ atoms the mean-field parameter is $1/N=10^{-4}$, and the Gross–Pitaevskii equation is accurate to that
order. **The example proves the corner is exact in the limit and quantitative when $N$ is genuinely large**, which is
the case the QCD version does not have.

### 8.7 The Gross–Pitaevskii healing length

For $^{87}$Rb at $n=6.6498\times10^{-84}$ and $a_{s}=100\,a_{0}$,

$$
\xi=\frac{1/2\pi}{\sqrt{2mgn}}=6.9112\times10^{27},
$$

with $g=4\pi(1/2\pi)^{2}a_{s}/m$. **The example gives the length below which the fluid description fails**, and
therefore the corner's radius in a real system.

### 8.8 Superfluid helium and $1/m$

$\kappa=1/m_{4}=8.2088\times10^{18}$, measured to four figures. **The example is the corner's exact
number**: a topological quantum that survives the deletion of the quantum potential.

### 8.9 A superconductor and $h/2e$

The flux quantum is

$$
\Phi_{0}=\frac{1}{2e}.
$$

The factor $2$ is the Cooper pair, and the mean-field theory of the condensate is the $N\to\infty$ limit of the pair
number. **The example proves the corner's variable is the order parameter's density and phase**, the same pair the
fluid uses.

### 8.10 The nuclear mean field

For $A=208$ nucleons, $1/A=4.8\times10^{-3}$. The shell model's mean field is accurate to that order, which is why
it works. **The example shows the corner is used wherever the constituent number is large**, and that its accuracy
tracks $1/N$ and not the coupling.

### 8.11 Hartree–Fock for an atom

For $N$ electrons the exchange correction is of order $1/N$, and for $N=10$ it is ten per cent. **The example shows
the same expansion in a non-relativistic setting**, with the same warning: $1/10$ is not small.

### 8.12 The Casimir ratio

$C_{A}=N=3$ and $C_{F}=(N^{2}-1)/2N=4/3$, so

$$
\frac{C_{A}}{C_{F}}=\frac{9}{4}=2.25.
$$

**The example is a pure group fact** and it is exact at $N=3$: it is the kind of number the corner can state without
a $1/N$ error.

### 8.13 The $\sigma$ meson at large $N$

In the $\mathrm{O}(N)$ linear sigma model the leading large-$N$ relation is

$$
m_{\sigma}=2m_{\pi},
$$

exact at $N=\infty$. At $N=3$ the observed $\sigma/f_{0}(500)$ is broad and sits near $2m_{\pi}$, which is the
qualitative success and the quantitative failure in one line. **The example proves the corner's predictions are
relations, not numbers.**

## 9. The mirror above $M_{VR}$

Above $M_{VR}$ the same corner transfers with $N=4$ and no order parameter.

| | below $M_{VR}$ | above $M_{VR}$ |
|---|---|---|
| $N$ | $3$ | $4$ |
| $1/N$ | $0.333$ | $0.250$ |
| $1/N^{2}$ | $0.111$ | $0.0625$ |
| the mean field | the condensate's direction | zero: $\Xi=0$ is the only stationary point |
| what the fluid has | an axis | no axis |
| the reduction | $16\to2$ invariants, with a direction | $16\to2$ invariants, without one |

**The improvement is real and small.** $1/4$ against $1/3$ is a $25\%$ improvement in the expansion parameter, and
it does not make the expansion small. The note's sentence is exact: the same corner, one phase up, is no better.

**The structural difference.** Below $M_{VR}$ the mean field has a direction and the fluid has an axis. Above, the
mean field is zero, so the reduction carries no direction and the corner describes a gas of quanta and not a
condensate. **A reader who imports the axis has imported the condensate with it.**

## 10. Checks

1. The two coordinates. $1/N$ at fixed $\lambda=g^{2}N$, and the gradient scaled. §1.1.
2. The endpoint. Zero, beside the other six. §1.2.
3. The value. $1/3=0.333$, $1/9=0.111$, and weak isospin's $1/2$. §1.3.
4. The kind of number. $N$ is a fact about the group, not a parameter and not a constant of the algebra. §2.1.
5. The contrast. $\alpha_s$ is a reading; $N=3$ is a definition. §2.2.
6. The near-miss. $1/N_f$ is refused because the rows carry a sum over $f$. §2.3.
7. The counting. Weight $N_{F}g^{2E-2V}=N^{2-2g}\lambda^{E-V}$. §3.1.
8. The genus expansion. Even powers of $1/N$ only. §3.1.
9. The consequences. Meson width $1/N$, baryon mass $N$, size $N^{1/3}$. §3.2.
10. The coupling. $\lambda=4.44$ at $M_Z$. §3.3.
11. The fluid. Five variables per point, eight with spin; continuity exact; Euler after the quantum potential. §5.
12. The exact number. $1/m_{4}=8.2088\times10^{18}$. §5.4.
13. The cost. Geometric sum $1.5$, a $50\%$ leading-order error. §7.1.
14. The mirror. $N=4$, $1/4$, and no axis. §9.

## Summary

The sixth corner is the mean-field limit: $1/N$ at fixed $g^{2}N$, with the gradient scaled. It turns a quantum field into
a fluid with five variables per point, keeps continuity exactly, and gets Euler's equation once the quantum potential
is dropped.

Its expansion parameter is $1/N=1/3$ for colour, and that number is not a parameter. It is the dimension of the
fundamental representation of $\mathrm{SU}(3)$, the same in every experiment, and no measurement can improve it. That
is why the corner's $33\%$ is a warning and not an error bar: the series ratio is $1/3$, the geometric sum is $1.5$,
and the leading term is not the answer.

What the corner keeps is structure: which diagrams are leading, why mesons are narrow, why baryons are heavy and
large, and the topological circulation $h/m$. What it keeps exactly is the group theory: $C_A/C_F=9/4$ and the
anomaly coefficients.

What it loses is everything spectral: interference, the discrete spectrum, tunnelling and fluctuations.

Its one quantitative success is the $\eta'$ mass, $2.8134\times10^{-20}$ against $958$. Its best calibration is the
$\rho$ width, $0.192$ against $0.333$ with a coefficient of $0.58$. Its exact number is $h/m_{4}$, to four figures.
None of the three is an error bar, and the corner should never be quoted as one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $N$ | the dimension of the fundamental of $\mathrm{SU}(3)$, equal to $3$ |
| $\lambda=g^{2}N$ | the 't Hooft coupling, held fixed in the limit |
| $g$ | the gauge coupling |
| $V$, $E$, $F$, $L$ | vertices, propagators, colour loops, loops of a diagram |
| $g_{\mathrm{genus}}$ | the genus of the surface the diagram is drawn on |
| $\rho$, $\mathbf{u}$, $S$ | density, velocity, phase: the fluid variables |
| $Q$ | the quantum potential, $-\frac{1}{8\pi^{2}m}\Box\sqrt{\rho}/\sqrt{\rho}$ |
| $f_{\pi}$ | the pion decay constant, $3.0127\times10^{-21}$ |
| $\chi_{\mathrm{top}}$ | the topological susceptibility, about $(5.8817\times10^{-21})^{4}$ |
| $h/m$ | the circulation quantum |

## Further Reading

- [Mean Field: The Large-$N$ Corner and the Fluid That Comes Out](Archives/Approximations/mean-field-the-large-n-corner-and-the-fluid-that-comes-out.html). The one-page statement of this corner, with the fluid equations and the failures.
- [Mean Field Above $M_{VR}$: One Quarter, Two Invariants, and the Trace](Archives/Approximations/mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html). The mirror, with $N=4$.
- [Large $N_c$ in QCD: The Worked Counting](Archives/Approximations/the-particular-cases-of-qcd--large-n-c-worked.html). The counting, worked through the meson, baryon and glueball sectors.
- [The Approximations of the Standard Model](approximations-of-the-standard-model.html). The seven corners, of which this is row 6, and the warning in §6.
- [The Adiabatic Corner: What One Wavelength Over One Scale Measures, in Fifteen Worked Examples](the-adiabatic-corner-what-one-wavelength-over-one-scale-measures-in-fifteen-worked-examples.html). Row 4, whose transport equation the fluid reproduces.
