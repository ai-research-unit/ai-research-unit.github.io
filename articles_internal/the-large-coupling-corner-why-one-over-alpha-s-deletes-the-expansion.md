# __The Large-Coupling Corner: Why $1/\alpha_s\to0$ Deletes the Expansion, and What Lives Where $\alpha_s$ Is of Order One__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

Internal working note. No menu links it and no sitemap lists it. Companion to *The Approximations of the Standard
Model*, whose row 7 this note expands, and to *The Large-Coupling Corner: The Non-Perturbative Limit and What It
Refuses*, whose claims it checks against numbers.

## Introduction

**The subject.** The seventh corner, the strong-coupling limit, written $1/\alpha_s\to0$. It is the only one of the seven that is not a limit in
the ordinary sense: nothing is sent to zero in the theory, and nothing is deleted from the Lagrangian. What is
removed is the method.

**The claim.** Three statements.

1. The corner is the reciprocal of a coordinate, not a coordinate. The ratio $1/\alpha_s$ is written so that the
   endpoint is zero and the seven corners share one convention; the physics at the endpoint is $\alpha_s$ of order
   one, where the expansion in $\alpha_s$ does not exist.
2. What survives there does so by not needing the expansion: instantons, the $\theta$ angle, confinement, the chiral
   condensate. Each is either exact by topology, or computed on a lattice, or organised by $1/N$.
3. The corner has no error bar in general, and the honest label for a strong-coupling number is the method that
   produced it, not a plus-or-minus.

**The answer.**

$$
\boxed{\;\frac{1}{\alpha_s}\to0\ \Longleftrightarrow\ \alpha_s\to\infty;\qquad \text{weight }e^{-2\pi/\alpha_s}=7.2\times10^{-24}\ \text{at }m_Z,\ \ 1.9\times10^{-3}\ \text{at }\alpha_s=1\;}
$$

**Why a note is needed.** The archive's version of this corner is correct and short, and it leaves three things
implicit that a reader will otherwise get wrong. First, the reciprocal convention hides that the corner is reached
by going *down* in energy, the opposite direction from the derivative cut. Second, "no error bar" is not the same as
"no accuracy": there are exactly three controlled methods and the note should say what each costs. Third, the
instanton weight is a function of $\alpha_s$, so the corner's own diagnostic moves across the corner: at $m_Z$ the
weight is $10^{-23}$ and the instanton is invisible; at $3.2676\times10^{-20}$ it is $10^{-6}$; at $\alpha_s=1$ it is
$10^{-3}$ and the instanton is the physics.

**The plan.** §1 fixes the convention. §2 is the series and why it fails. §3 is dimensional transmutation and the
arithmetic that measures the corner's precision. §4 is what survives. §5 is the three controlled exceptions. §6 is
what cannot be done. §7 is thirteen worked examples with numbers. §8 is the corner's boundary in the $(Q,\alpha_s)$
plane. §9 is the mirror above $M_{VR}$. §10 is the checks.

## 1. A corner that is not a limit

### 1.1 The convention

The other six coordinates are ratios whose small side is the physical one: $v$, $\alpha/\pi$, $\varepsilon_{\mathrm{ad}}$,
$p/\Lambda$, $1/N$. This one is written with the physical quantity in the denominator:

$$
\frac{1}{\alpha_s}\longrightarrow0\qquad\Longleftrightarrow\qquad \alpha_s\longrightarrow\infty .
$$

**Why write it that way.** Because the note's rule is that every endpoint is zero, and the rule is worth more than
the aesthetics. The inversion is a notational act, and it is the only one of the seven.

**What it costs.** A reader can mistake the corner for "the limit of infinite coupling", which sounds like a
statement about a theory that does not exist. It is not: the corner is the *region* where $\alpha_s$ is of order one
and the expansion is unavailable, and its boundary is where the first few terms stop decreasing.

### 1.2 Nothing is deleted

Every other corner removes a term, a field, or a class of operators. This one removes nothing.

$$
\mathcal{L}_{\mathrm{n.p.}}=\mathcal{L}^{(4)}+\frac{\theta\,g_s^{2}}{32\pi^{2}}\,G\tilde G .
$$

The Lagrangian is the general one, and it is *longer* than the broken-phase one, because the $\theta$ line that the
unitary gauge hid becomes a line. The corner is the display read at a coupling where its own series has no small
parameter.

**The structural consequence.** There is no first neglected term, so there is no truncation and no radius in the
lattice's sense. This is why the corner is the complement of coordinate 4 rather than a point of the lattice, and why
calling it a corner is a deliberate abuse.

### 1.3 It looks down, not up

The decoupling limit looks up: new physics at $\Lambda\gg p$. The strong-coupling limit looks down: the coupling grows
as the energy falls, and the corner is at the bottom.

| corner | direction in energy | what is at the far end |
|---|---|---|
| decoupling limit, row 5 | up, to $\Lambda$ | new fields, integrated out |
| strong-coupling limit, row 7 | down, to $\Lambda_{QCD}$ | the same fields, strongly coupled |

**The two corners are the two directions of the same axis.** That is why they are often confused and why §6 of the
derivative-cut note separates the two $\Lambda$'s.

### 1.4 Asymptotic freedom, stated once

$$
\beta(g_s)=-\frac{b_0}{16\pi^{2}}g_s^{3}-\frac{b_1}{\left(16\pi^{2}\right)^{2}}g_s^{5}-\cdots,
\qquad b_0=11-\frac{2}{3}n_f .
$$

With $n_f=6$, $b_0=7$; with $n_f=5$, $b_0=23/3$; with $n_f=3$, $b_0=9$.

**The sign is the corner's existence.** $b_0>0$ means the coupling decreases as the scale rises, so the perturbative
regime is the ultraviolet and the strong regime is the infrared. A theory with $b_0<0$ would have the opposite
behaviour and no such corner at low energy.

## 2. The series, and why it fails

### 2.1 What perturbation theory computes

A physical quantity is expanded as

$$
\mathcal{A}=\sum_{n\ge0}a_{n}\left(\frac{\alpha_s}{\pi}\right)^{n}.
$$

At $m_Z$, $\alpha_s/\pi=0.0375$, so the first terms are $1$, $0.0375a_1$, $1.4\times10^{-3}a_2$, and the series is
useful as long as the $a_n$ do not grow too fast.

**They do grow.** The number of diagrams at order $n$ grows like $n!$, and the coefficients inherit the growth. The
series has zero radius of convergence: it is asymptotic, not convergent.

### 2.2 The factorial growth, in numbers

| $n$ | $n!$ | $\left(\alpha_s/\pi\right)^{n}$ at $m_Z$ | the product |
|---|---|---|---|
| $1$ | $1$ | $3.8\times10^{-2}$ | $3.8\times10^{-2}$ |
| $5$ | $1.2\times10^{2}$ | $7.4\times10^{-8}$ | $8.9\times10^{-6}$ |
| $10$ | $3.6\times10^{6}$ | $5.5\times10^{-15}$ | $2.0\times10^{-8}$ |
| $20$ | $2.4\times10^{18}$ | $3.0\times10^{-29}$ | $7.3\times10^{-11}$ |
| $30$ | $2.7\times10^{32}$ | $1.7\times10^{-43}$ | $4.5\times10^{-11}$ |

**Read the last column.** It falls and then rises, and the minimum is the best truncation. At $m_Z$ the minimum is
around $10^{-11}$, so the series is usable to eleven digits in principle and to the accuracy of the computed
coefficients in practice.

**At $\alpha_s=1$ the same table is different.** With $\alpha_s/\pi=0.318$, the product at $n=5$ is
$1.2\times10^{2}\times3.3\times10^{-3}=0.39$, at $n=10$ it is $3.6\times10^{6}\times1.0\times10^{-5}=36$. The
series diverges from the first term, and there is no best truncation.

### 2.3 The Borel plane and the renormalon

The standard resummation defines

$$
B(\mathcal{A})(u)=\sum_{n}\frac{a_{n}}{n!}u^{n},
$$

and the answer is the integral of $B$ along the positive axis. If $B$ has a pole on the axis, the integral is
ambiguous, and the ambiguity is the size of the non-perturbative correction the series cannot see.

**The pole is at $u=2\pi/b_0$**, and the ambiguity it produces is of order

$$
\delta\mathcal{A}\sim\left(\frac{\Lambda_{QCD}}{Q}\right)^{p},
$$

with $p$ fixed by the operator's dimension: $p=1$ for a linear quantity such as a pole mass, $p=2$ for a
two-jet-like observable.

**The numbers.**

| $Q$ | $\left(\Lambda/Q\right)$ with $\Lambda=2.8755\times10^{-21}$ | $\left(\Lambda/Q\right)^{2}$ |
|---|---|---|
| $m_Z=2.9797\times10^{-18}$ | $9.7\times10^{-4}$ | $9.3\times10^{-7}$ |
| $3.2676\times10^{-19}$ | $8.8\times10^{-3}$ | $7.7\times10^{-5}$ |
| $6.5352\times10^{-20}$ | $4.4\times10^{-2}$ | $1.9\times10^{-3}$ |
| $3.2676\times10^{-20}$ | $8.8\times10^{-2}$ | $7.7\times10^{-3}$ |
| $1.6338\times10^{-20}$ | $0.18$ | $3.1\times10^{-2}$ |

**The table is the corner's boundary in one display.** Above $6.5352\times10^{-20}$ the ambiguity is below a per cent;
below $3.2676\times10^{-20}$ it is a few per cent; at $1.6338\times10^{-20}$ it is thirty per cent. The perturbative
description degrades continuously, and the corner begins where the last column is of order one.

### 2.4 What "the expansion does not exist" means precisely

It does not mean that no term can be computed. It means three things.

1. The series is asymptotic, so the sum of all terms is not the answer; the answer is the Borel sum plus a
   non-perturbative piece.
2. The non-perturbative piece is of order $(\Lambda/Q)^{p}$, which at low $Q$ is not small.
3. The coefficients $a_n$ are known only to a finite order, so the "best truncation" of §2.2 is not available in
   practice for $n$ large.

**The honest sentence.** At $\alpha_s$ of order one, perturbation theory is not wrong; it is incomplete in a way
that cannot be completed by computing more terms.

## 3. Dimensional transmutation

### 3.1 The formula

The one-loop running can be integrated to define a scale:

$$
\Lambda=\mu\exp\left(-\frac{2\pi}{b_0\,\alpha_s(\mu)}\right),\qquad b_0=11-\frac{2}{3}n_f .
$$

$\Lambda$ is independent of $\mu$ at one loop, which is what makes it a scale rather than a bookkeeping device.

**The classical theory has no scale.** $g_s$ is a dimensionless number and the quark masses aside there is no mass.
The quantum theory has one, and it comes from a dimensionless coupling. That is dimensional transmutation.

### 3.2 The arithmetic, and what it measures

With $n_f=5$, $b_0=23/3=7.667$, $\alpha_s(m_Z)=0.1179$ and $m_Z=2.9797\times10^{-18}$,

$$
\Lambda=91.19\times\exp\left(-\frac{2\pi}{7.667\times0.1179}\right)
=91.19\times e^{-6.945}=2.8755\times10^{-21}.
$$

The measured value is $\Lambda_{\overline{\mathrm{MS}}}^{(5)}=6.862\times10^{-21}$. The ratio is

$$
\frac{88}{210}=0.42,
$$

a factor of $2.4$. **That factor is the corner's precision when no lattice is available**: it is the higher-order
ambiguity of a series that is not converging, and it is honest to quote it as the error of a one-loop transmutation.

**With $n_f=3$**, $b_0=9$ and $\alpha_s(3.2676\times10^{-20})=0.47$ gives $\Lambda\approx7.3848\times10^{-21}$,
against $\Lambda^{(3)}\approx1.111\times10^{-20}$. The discrepancy is smaller because the coupling is larger and the
logarithm shorter.

### 3.3 The parameter count does not move

$\Lambda$ is not a nineteenth parameter. It is $\alpha_s$ read at a scale, and $\alpha_s$ is already one of the
nineteen.

**The distinction.** A parameter is a coefficient the Lagrangian carries; a scale is the unit in which the
coefficients are expressed. Changing the renormalisation point changes $\Lambda$ and leaves the physics; changing a
parameter changes the physics.

**The test.** Count the rows: forty-nine before and after. Count the parameters: nineteen before and after. The
corner adds a unit and not a number.

## 4. What survives

### 4.1 The instanton

A finite-action solution of the Euclidean Yang–Mills equation with unit topological charge. Its action is

$$
S=\frac{8\pi^{2}}{g_s^{2}}=\frac{2\pi}{\alpha_s},
$$

so its weight in the path integral is

$$
e^{-S}=e^{-2\pi/\alpha_s}.
$$

**The numbers, across the corner.**

| $\alpha_s$ | where | $2\pi/\alpha_s$ | weight |
|---|---|---|---|
| $0.118$ | $m_Z$ | $53.3$ | $7.2\times10^{-24}$ |
| $0.212$ | $m_b$ | $29.7$ | $1.3\times10^{-13}$ |
| $0.318$ | $4.1499\times10^{-20}$ | $19.8$ | $2.6\times10^{-9}$ |
| $0.45$ | $3.2676\times10^{-20}$ | $14.0$ | $8.6\times10^{-7}$ |
| $0.673$ | $1.307\times10^{-20}$ | $9.33$ | $8.8\times10^{-5}$ |
| $0.93$ | $9.8028\times10^{-21}$ | $6.8$ | $1.1\times10^{-3}$ |
| $1.23$ | $8.169\times10^{-21}$ | $5.1$ | $6.0\times10^{-3}$ |

**The table is the corner's own diagnostic.** At $m_Z$ the instanton is invisible, which is why perturbation theory
works there. At $9.8028\times10^{-21}$ the weight is $10^{-3}$, and the instanton is part of the physics.

**Why the exponential matters.** $e^{-1/\alpha}$ has no Taylor series at $\alpha=0$: every derivative vanishes. No
order of perturbation theory contains it, which is exactly why the corner exists.

### 4.2 The $\theta$ angle

$$
\mathcal{L}_{\theta}=\frac{\theta\,g_s^{2}}{32\pi^{2}}\,G\tilde G .
$$

$G\tilde G$ is a total derivative, so in the perturbative corners it integrates away. Here it cannot: on an
instanton the integral is the winding number, so $\theta$ multiplies $e^{i\theta n}$ in the $n$-instanton sector and
the vacuum becomes a superposition of sectors.

**The bound.** The neutron electric dipole moment bounds $|\theta|\lesssim10^{-10}$. The smallness is the strong CP
problem: $\theta$ is a parameter with a bound and no row, and nothing in the eight lines explains why it is small.

### 4.3 Confinement

The potential between a static quark and antiquark grows linearly at long distance:

$$
V(r)=\sigma r,\qquad \sigma\approx2.1034\times10^{-40},\qquad \sqrt{\sigma}\approx1.4508\times10^{-20}.
$$

**The numbers.** String breaking happens at about $2.962\times10^{19}$, when the energy in the string exceeds
$2m_{B}$. The Regge slope is

$$
\alpha'=\frac{1}{2\pi\sigma}=7.5863\times10^{38},
$$

against the measured $8.4292\times10^{38}$ from the leading trajectories, which is a ten-per-cent check of the
string picture.

**No derivation.** The lattice computes confinement; nobody derives it from the eight lines. This is the largest open
problem attached to any corner of the note, and it is a problem about the theory and not about the approximation.

### 4.4 The chiral condensate

$$
\langle\bar qq\rangle=-\left(8.8879\times10^{-21}\right)^{3}=-7.0127\times10^{-61},\qquad f_{\pi}=3.0127\times10^{-21}.
$$

The Gell-Mann–Oakes–Renner relation is the check:

$$
m_{\pi}^{2}f_{\pi}^{2}=2m_{q}\left|\langle\bar qq\rangle\right|.
$$

With $m_{\pi}=4.5606\times10^{-21}$, $f_{\pi}=3.0127\times10^{-21}$ and $m_q=1.1437\times10^{-22}$,

$$
\text{left}=1.8924\times10^{-82},\qquad \text{right}=1.6074\times10^{-82},
$$

a fifteen-per-cent agreement at leading order in chiral perturbation theory. **The example shows the corner's
numbers entering a controlled expansion from the other side.**

### 4.5 The $\eta'$

The axial anomaly plus instantons give the $\eta'$ its large mass. The Witten–Veneziano relation is

$$
m_{\eta'}^{2}=\frac{2N_f}{f_{\pi}^{2}}\,\chi_{\mathrm{top}},\qquad \chi_{\mathrm{top}}=\left(5.8817\times10^{-21}\right)^{4},
$$

which gives $2.8134\times10^{-20}$ against the measured $3.1297\times10^{-20}$. **This is the corner's cleanest
quantitative success**, and its ten-per-cent error is the $1/N$ correction: the relation is a large-$N$ statement
computed with $N=3$ data.

### 4.6 The sphaleron

The saddle point of the electroweak theory that changes the Chern–Simons number by one:

$$
E_{\mathrm{sph}}=\frac{4\pi v}{g}B\left(\frac{\lambda}{g^{2}}\right),
$$

with $B$ between $1.5$ and $2.7$ for the physical Higgs mass. The prefactor is

$$
\frac{4\pi v}{g}=\frac{4\pi\times246.22}{0.652}=1.5521\times10^{-16},
$$

so $E_{\mathrm{sph}}\approx7$ to $4.2479\times10^{-16}$, commonly quoted as $2.9408\times10^{-16}$.

**The rate.** $\Gamma\propto T^{4}\exp\left(-E_{\mathrm{sph}}/T\right)$. At $T=3.2676\times10^{-18}$ the exponent is
$-90$ and the Boltzmann factor is $8\times10^{-40}$; at $T=4.9014\times10^{-18}$ it is $9\times10^{-27}$.

**Why it matters.** Baryon number is violated at a rate that is negligible today and was large in the early
universe. The corner's exponential is the reason the universe can have a baryon asymmetry and the reason the
Standard Model cannot explain its size.

## 5. Three controlled exceptions

A corner with no expansion parameter is not automatically a corner with no accuracy. There are exactly three ways to
get one, and each has a cost.

| method | what supplies the error | what it costs |
|---|---|---|
| exact by symmetry or topology | none: the result is exact | the class is small: anomalies, index theorems, BPS bounds |
| the lattice | the spacing $a$, the volume, the extrapolation | a numerical error falling as $a^{2}$, and no analytic formula |
| large $N$ | $1/N=1/3$ | the mean-field limit's warning, not an error bar |

**Everything else is uncontrolled.** A variational ansatz gives an energy with no bound; a strong-coupling expansion
gives a series with a finite radius that must be specified; a model of the QCD vacuum gives numbers whose relation to
QCD is a hypothesis.

**The discipline.** A number computed here must be labelled with the method that produced it. "From the lattice at
$a=1.481\times10^{18}$" and "from an instanton model" are different kinds of statement, and the corner's honesty
consists in not trading one for the other.

## 6. What cannot be done

**No Feynman expansion.** The vertex count of fifty-three is meaningless here. A reader who carries the tally into
this corner has carried an object that does not exist in it.

**No generic error bar.** The three exceptions are exceptions. A generic strong-coupling question has no error bar,
and the honest answer is "unknown" rather than a number with a guess attached.

**No direct observation of the objects.** No soliton and no instanton has been observed as a particle. Their evidence
is indirect: the $\eta'$ mass, the $\theta$ bound, the anomaly, the lattice spectrum.

**No derivation of confinement.** The lattice computes it; nobody derives it.

**No quark masses from the corner alone.** The quark masses are parameters, and the corner does not fix them; the
lattice fixes combinations of them, which is a different statement.

## 7. Thirteen worked examples

### 7.1 The instanton weight at $m_Z$

$2\pi/0.1179=53.3$ and $e^{-53.3}=7.2\times10^{-24}$. **The example proves the instanton is invisible where
perturbation theory works**, and that the invisibility is a number, not a principle.

### 7.2 The instanton weight at $3.2676\times10^{-20}$

With $\alpha_s(3.2676\times10^{-20})=0.45$, $2\pi/\alpha_s=13.96$ and $e^{-13.96}=8.6\times10^{-7}$. **The example proves
the weight moves by seventeen orders across the corner**, and that the corner's boundary is where it reaches $10^{-3}$.

### 7.3 The one-loop transmutation

$\Lambda=2.8755\times10^{-21}$ against $210$ measured, a factor $2.4$. **The example is the corner's precision**: the
same formula with two loops gives about $6.5352\times10^{-21}$, which is the improvement the next order buys.

### 7.4 The string tension

$\sigma=2.1034\times10^{-40}$ and $\sqrt{\sigma}=1.4508\times10^{-20}$. **The example gives the
corner's energy scale**: the mass of a string one Planck length long is about $10^{-20}$, which is why the hadrons sit where
they do.

### 7.5 The Regge slope

$\alpha'=1/(2\pi\sigma)=7.5863\times10^{38}$ against $0.9$ measured. **The example is a ten-per-cent check of
the string picture**, and it is the kind of check the corner can make: a relation between two measured quantities,
not a prediction from first principles.

### 7.6 The $\eta'$ mass

$2.8134\times10^{-20}$ from Witten–Veneziano against $958$. **The example proves a non-perturbative mass can be computed
from a perturbative anomaly plus a topological susceptibility**, and that the residual is a $1/N$ effect.

### 7.7 The chiral condensate and GOR

$\langle\bar qq\rangle=-(8.8879\times10^{-21})^{3}$, and $m_{\pi}^{2}f_{\pi}^{2}=1.8924\times10^{-82}$
against $2m_q|\langle\bar qq\rangle|=1.41\times10^{-4}$. **The example shows the corner's numbers entering a
controlled expansion**, chiral perturbation theory, which is a different corner of a different theory.

### 7.8 The $\theta$ bound and the neutron EDM

$|\theta|\lesssim10^{-10}$ from $d_n<9.3\times10^{-59}$. **The example proves a total derivative can
become a measured quantity**: in the perturbative corners $\theta$ is unobservable, and here it is bounded.

### 7.9 The sphaleron

$E_{\mathrm{sph}}\approx2.9408\times10^{-16}$, and the rate at $T=3.2676\times10^{-18}$ is suppressed by $8\times10^{-40}$.
**The example proves the corner's exponential is a cosmological statement**: baryon number violation is fast only
above the electroweak scale.

### 7.10 The axion

The axion's mass and decay constant satisfy

$$
m_{a}f_{a}\approx m_{\pi}f_{\pi}\sqrt{\frac{m_{u}m_{d}}{m_{u}+m_{d}}},
$$

which gives $m_a\approx1.8625\times10^{-34}\times\left(3.2676\times10^{-8}/f_{a}\right)$. **The example shows the
corner's most famous hypothetical inhabitant**, and that its mass is set by the same condensate as the $\eta'$'s.

### 7.11 The lattice spacing

A lattice at $a=1.481\times10^{18}$ has $a^{-1}=1.0783\times10^{-19}$, so the ultraviolet cutoff is about $9.8028\times10^{-20}$
and the discretisation error falls as $a^{2}\Lambda_{QCD}^{2}\approx(0.30\times0.2)^{2}=3.7\times10^{-3}$.
**The example quantifies the second controlled method**: the error is a number, and it is the lattice's own.

### 7.12 The hadronic vacuum polarisation

The muon's anomalous moment receives a quark-loop contribution that is entirely non-perturbative at the relevant
momenta. It is computed from $e^{+}e^{-}$ data or from the lattice, and the two differ at the few-per-mille level of
the term — enough to change the significance of the measured discrepancy. **The example proves the corner is needed
by a perturbative calculation**, and that its error propagates into a precision measurement.

### 7.13 The running across thresholds

| scale | $\alpha_s$ (one loop) | $\alpha_s$ (measured) |
|---|---|---|
| $m_Z$ | $0.118$ (input) | $0.1179$ |
| $m_t$ | $0.108$ | — |
| $m_b$ | $0.212$ | $0.226$ |
| $4.1499\times10^{-20}$ | $0.318$ | about $0.38$ |
| $3.2676\times10^{-20}$ | $0.357$ | about $0.45$ |
| $1.6338\times10^{-20}$ | $0.554$ | — |
| $9.8028\times10^{-21}$ | $0.932$ | — |

**The example is the corner's boundary, computed.** The one-loop values run low by ten to twenty per cent at the
bottom, which is the same higher-order ambiguity as §3.2, and the crossing $\alpha_s=1$ sits between $250$ and
$9.8028\times10^{-21}$ — the number the note calls $\Lambda_{QCD}\approx9.8028\times10^{-21}$.

## 8. The corner's boundary

### 8.1 Where the corner starts

The corner starts where the best truncation of §2.2 stops improving, which is where

$$
\frac{\alpha_s}{\pi}\times n_{\mathrm{typ}}\sim1 .
$$

**In numbers.** At $m_Z$ the series is good to $10^{-11}$ in principle. At $6.5352\times10^{-20}$ the renormalon
ambiguity is $0.2\%$. At $3.2676\times10^{-20}$ it is $0.8\%$. At $1.6338\times10^{-20}$ it is $3\%$. At $9.8028\times10^{-21}$
the coupling is $0.93$ and the expansion is over.

### 8.2 The band, not a point

The corner is a band in $Q$: roughly $200$ to $1.6338\times10^{-20}$, where $\alpha_s$ crosses one. The width of the
band is the scheme dependence of $\alpha_s$ and the higher-order ambiguity, and it is about a factor two.

**Why a band and not a point.** $\alpha_s$ is not a physical quantity; only its product with a process-dependent
coefficient is. "$\alpha_s=1$" is a scheme-dependent statement, and the corner's boundary inherits the dependence.

### 8.3 What the band is made of

| $Q$ | what is there |
|---|---|
| above $3.2676\times10^{-19}$ | perturbative QCD, jets, precision |
| $2$–$3.2676\times10^{-19}$ | perturbative with power corrections, charmonium |
| $1$–$6.5352\times10^{-20}$ | the borderline: instantons $10^{-6}$, renormalons $1\%$ |
| $300$–$1.6338\times10^{-20}$ | the corner: $\alpha_s$ of order one, instantons $10^{-3}$ |
| below $9.8028\times10^{-21}$ | chiral perturbation theory, the hadron spectrum, confinement |

**The last row is the important one.** Below the corner the description is not "QCD at strong coupling"; it is a
*different* effective theory, chiral perturbation theory, with its own expansion. The corner is the seam between the
two, and it is the only corner of the seven whose far side is another Lagrangian rather than a truncation.

## 9. The mirror above $M_{VR}$

Above $M_{VR}$ the same corner is empty.

| | below $M_{VR}$ | above $M_{VR}$ |
|---|---|---|
| the group | $\mathrm{SU}(3)_c$ | $\mathrm{SU}(4)$ |
| $b_0$ | $7$ to $9$ | positive |
| the coupling at the phase's own scale | grows toward the infrared | small, and stays small |
| the instanton weight inside the window | reaches $10^{-3}$ at $9.8028\times10^{-21}$ | between $10^{-47}$ and $10^{-202}$ |
| the corner | full | empty |

**The note's sentence, and what it means.** "Above $M_{VR}$ the corner is empty, because asymptotic freedom puts the
smallest coupling where the description is best, and below it the corner is full." The weight $e^{-2\pi/\alpha}$ is
a monotone function of $\alpha$, so a window in which $\alpha$ never becomes large has a weight that never becomes
of order one. Below $M_{VR}$ the window reaches $9.8028\times10^{-21}$ and the weight reaches $10^{-3}$; above, it does
not.

**The structural point.** One corner, two opposite verdicts, and the difference is where the window's lower end sits
relative to the scale at which the coupling becomes strong. That is a fact about the phase's content, not about the
corner.

## 10. Checks

1. The convention. $1/\alpha_s\to0$ is $\alpha_s\to\infty$, and the inversion is notational. §1.1.
2. Nothing deleted. The Lagrangian is the general one plus $\theta$. §1.2.
3. The direction. The corner looks down in energy, the derivative cut looks up. §1.3.
4. The sign. $b_0>0$ is the corner's existence. §1.4.
5. The series. Asymptotic, factorial growth, best truncation at $m_Z$ around $10^{-11}$. §2.2.
6. The renormalon. Ambiguity $(\Lambda/Q)^{p}$, $0.2\%$ at $6.5352\times10^{-20}$. §2.3.
7. The transmutation. $2.8755\times10^{-21}$ against $210$, a factor $2.4$. §3.2.
8. The count. Nineteen parameters before and after; $\Lambda$ is a unit. §3.3.
9. The instanton. $S=2\pi/\alpha_s$, weight $7.2\times10^{-24}$ at $m_Z$. §4.1.
10. The $\theta$ angle. A total derivative made physical, bounded at $10^{-10}$. §4.2.
11. The string. $\sigma=2.1034\times10^{-40}$, $\alpha'=7.5863\times10^{38}$. §4.3.
12. The $\eta'$. $2.8134\times10^{-20}$ against $958$. §4.5.
13. The sphaleron. $2.9408\times10^{-16}$, and $8\times10^{-40}$ at $3.2676\times10^{-18}$. §4.6.
14. The three methods. Symmetry, lattice, large $N$, and nothing else. §5.
15. The mirror. Full below $M_{VR}$, empty above. §9.

## Summary

The seventh corner is written $1/\alpha_s\to0$ and means $\alpha_s$ of order one. Nothing is deleted from the
Lagrangian and nothing is sent to zero in the theory; the expansion is removed, and with it the first neglected term
and the error bar.

The series it removes is asymptotic. Its coefficients grow factorially, its Borel transform has a pole, and the
ambiguity is of order $(\Lambda/Q)^{p}$: $9\times10^{-7}$ at $m_Z$, $0.2\%$ at $6.5352\times10^{-20}$, $3\%$ at
$1.6338\times10^{-20}$. The corner begins where that ambiguity is of order one, which is a band of $200$ to
$1.6338\times10^{-20}$ and not a point.

What lives there does so without the expansion: instantons with weight $e^{-2\pi/\alpha_s}$, $7.2\times10^{-24}$ at
$m_Z$ and $10^{-3}$ at $9.8028\times10^{-21}$; a $\theta$ angle that stops being a total derivative and is bounded at
$10^{-10}$; confinement with $\sigma=2.1034\times10^{-40}$; a chiral condensate of $-(8.8879\times10^{-21})^{3}$; and
an $\eta'$ at $2.8134\times10^{-20}$ against $958$.

Accuracy exists in exactly three ways: exact by symmetry, controlled by a lattice spacing, or organised by $1/N$.
Everything else is uncontrolled, and the honest label for a strong-coupling number is the method that produced it.

Dimensional transmutation is the corner's structural contribution: a scale from a dimensionless coupling, which
changes no parameter count and introduces a unit — and whose one-loop arithmetic, $2.8755\times10^{-21}$ against $210$, is
the measure of how little the perturbative machinery can say here.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\alpha_s$ | the strong coupling; $0.1179$ at $m_Z$ |
| $b_0$ | the one-loop beta coefficient, $11-\frac{2}{3}n_f$ |
| $\Lambda_{QCD}$ | the transmuted scale: $2.8755\times10^{-21}$ at one loop, $6.862\times10^{-21}$ measured |
| instanton | a finite-action Euclidean solution with unit topological charge |
| $S$ | the instanton action, $8\pi^{2}/g_s^{2}=2\pi/\alpha_s$ |
| $\theta$ | the coefficient of $G\tilde G$; a total derivative made physical |
| $\sigma$ | the string tension, $2.1034\times10^{-40}$ |
| $\alpha'$ | the Regge slope, $1/(2\pi\sigma)$ |
| $\chi_{\mathrm{top}}$ | the topological susceptibility, $(5.8817\times10^{-21})^{4}$ |
| renormalon | the pole in the Borel plane that makes the series ambiguous |
| $E_{\mathrm{sph}}$ | the sphaleron energy, about $2.9408\times10^{-16}$ |

## Further Reading

- [The Large-Coupling Corner: The Non-Perturbative Limit and What It Refuses](Archives/Approximations/the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html). The one-page statement of this corner, with $\theta$, confinement and the three methods.
- [The Large-Coupling Corner Above $M_{\mathrm{VR}}$: An Empty Corner, the Removable Angle, and the Weight Between $10^{-47}$ and $10^{-202}$](Archives/Approximations/the-large-coupling-corner-above-m-c-the-removable-angle-and-the-weight-between-ten-to-the-minus-forty-seven-and-ten-to-the-minus-two-hundred-and-two.html). The mirror, where the corner is empty.
- [Mean Field: The Large-$N$ Corner and the Fluid That Comes Out](Archives/Approximations/mean-field-the-large-n-corner-and-the-fluid-that-comes-out.html). The third controlled method, and its $1/3$.
- [The Approximations of the Standard Model](approximations-of-the-standard-model.html). The seven corners, of which this is row 7, and the budget in §6.
- [The Derivative Cut: What $p/\Lambda\to0$ Deletes](the-derivative-cut-what-p-over-lambda-deletes-and-the-one-symbol-the-standard-model-cannot-value.html). The corner that looks up, and the other $\Lambda$.
