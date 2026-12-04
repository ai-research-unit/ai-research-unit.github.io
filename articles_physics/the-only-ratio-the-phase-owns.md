# __The Only Ratio the Phase Owns__

----> <a href="../articles_physics_simplified/the-only-ratio-the-phase-owns_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Eight of the phase's nine limits are run by a quantity the *process* brings: an energy, a
temperature, a momentum, a variation, a truncation order. The ninth is different, and the difference is easy to miss
because it is written in the same notation. The trace-mode limit is $\mu_\Xi/(\mu_\Xi+4\mu_s)\to0$, and its small
parameter is made of the theory's own masses. What kind of limit is a limit in a parameter, and what does it do that
the other eight cannot?

**The claim.** $\mu_\Xi/(\mu_\Xi+4\mu_s)\to0$ is the one limit of the nine whose small parameter is a parameter of
the theory rather than a property of a process. It is a ratio of the two scalar masses — the phase's only internal
mass ratio — and it freezes one direction of the matrix while letting fifteen fluctuate. It is a Born–Oppenheimer
split inside a single row of the density, not a deletion of the row. Its other end, at ratio one, is $\mu_s=0$, where
the sixteen scalars become degenerate and an accidental $\mathrm{O}(16)$ appears in the quadratic sector.

**The answer.**

$$
\boxed{\;r\equiv\frac{\mu_\Xi}{\mu_\Xi+4\mu_s}\to0:\ \text{one direction frozen, fifteen fluctuating},
\qquad
r=1\iff\mu_s=0\iff\text{sixteen degenerate}\;}
$$

**What this article is not.** It is not the decoupling article, although both use the same two eigenvalues;
decoupling is run by $E/\mu_\Xi$ and removes the scalars, while this is run by the mass ratio and keeps them. It is not
a claim that the ratio has a value; neither mass does. It is not a computation of the effective potential after the
freeze; that is the potential's article and this one's job is the limit's structure.

**Standing.** Eleven rows, seven vertex types, ten constants. The ratio is built from two of the ten: $\mu_\Xi$ and
$\mu_s$. Both are parameters and neither has a measured value, so the ratio is a *parameter* in the predictive sense
only if its value were known, which it is not; what it is, and what the article claims, is a parameter of the theory
rather than of the process. The four quartics are held and none has a value. The count of sixteen scalar components
is exact and is the only integer the article uses.

## The One Small Parameter the Theory Supplies

The nine limits are usually tabulated by their endpoints. Tabulated by *whose quantity is sent*, they split cleanly.

| limit | small parameter | whose quantity | the phase owns it? |
|---|---|---|---|
| classical | $h/2\pi\to0$ | a solution's loops | the constant, not the value |
| short-wavelength | $\varepsilon\to0$ | a solution's variation | no: it is a velocity |
| low-energy | $p/\Lambda\to0$ | a process's momentum | no: $\Lambda$ is unnamed |
| mean-field | $1/N\to0$ | the group's $N=4$ | yes, and it is not small |
| strong-coupling | $1/g_4\to0$ | the coupling | the slot, not the value |
| decoupling | $E/\mu_\Xi\to0$ | a process's energy | the mass, not the energy |
| trace-mode | $\mu_\Xi/(\mu_\Xi+4\mu_s)\to0$ | **the two masses alone** | yes, as a parameter |
| high-temperature | $\mu_\Xi/T\to0$ | a process's temperature | the mass, not the temperature |
| homogeneous | $\partial^{2}/m^{2}\to0$ | a configuration's variation | no: it is a derivative |

Only the seventh row has nothing from a process in it. Every other ratio has at least one quantity that a solution, a
probe or a bath supplies. The trace-mode ratio has two masses and no third thing, which is why it is the phase's own.

**The distinction in one sentence.** A limit in a process quantity says *this experiment is at low energy*; a limit in
a parameter ratio says *this theory has two scales and they are far apart*. The first is a statement about a probe,
the second about the density.

**Why no other ratio of this kind exists.** A parameter ratio needs two parameters that can be compared. The phase
has one coupling, two masses and four quartics: the masses can be compared with each other, the coupling cannot be
compared with anything, and the quartics are dimensionless and enter only at higher order. So there is exactly one
such ratio, and it is this one.

## The Ratio and What It Measures

Define the ratio and read its ends.

$$
r=\frac{\mu_\Xi}{\mu_\Xi+4\mu_s}.
$$

| regime | $r$ | trace eigenvalue | what the matrix does |
|---|---|---|---|
| $\mu_s>0$ | $0<r<1$ | $\mu_\Xi+4\mu_s>\mu_\Xi$ | trace direction heavy; fifteen light |
| $\mu_s=0$ | $r=1$ | equal to $\mu_\Xi$ | all sixteen degenerate |
| $-\mu_\Xi/4<\mu_s<0$ | $r>1$ | lighter than $\mu_\Xi$ | trace direction light; fifteen heavy |
| $\mu_s\le-\mu_\Xi/4$ | undefined or negative | not positive | $\Xi=0$ not a minimum |

The corner is the $r\to0$ end, which is $\mu_s\to+\infty$ at fixed $\mu_\Xi$, or $\mu_\Xi\to0$ at fixed positive
$\mu_s$. The other end, $r\to1$, is $\mu_s\to0$ and is *not* a corner: it is the degenerate-scalar case, a case and
not a limit. The region $r>1$ is not part of the corner at all, because the corpus's symmetric minimum requires
$\mu_\Xi+4\mu_s>0$, and a ratio above one describes a hierarchy that runs the other way. The article's claim is about
the interval $(0,1)$, and it says so.

**What $r\to0$ means.** The trace direction becomes infinitely heavy relative to the fifteen traceless directions. An
infinitely heavy direction does not fluctuate: it sits at the minimum of its own potential, which at $\Xi=0$ is
$\varphi=0$. So the matrix is constrained to be traceless, and fifteen real components remain.

**What $r=1$ means.** The shift $4\mu_s$ vanishes, the two eigenvalues coincide, and all sixteen components have the
same mass. Nothing is frozen and nothing is heavy.

## Freezing One Direction

The limit is a Born–Oppenheimer split, and the analogy is exact enough to be worth stating.

**The split.** In the Born–Oppenheimer approximation a molecule's heavy nuclei are fixed while the light electrons
adjust. Here the heavy coordinate is $\varphi=\tfrac12\operatorname{tr}\Xi$ and the light coordinates are the fifteen
traceless components. As $r\to0$ the heavy coordinate's mass goes to infinity, so its kinetic and fluctuation terms
are suppressed by $1/(\mu_\Xi+4\mu_s)$, and it is pinned at its minimum while the fifteen adjust to the pinned value.

**What the light fields see.** The potential's quartic terms, evaluated at $\varphi=0$, become a potential on the
traceless matrix alone. The quartics do not delete: $\operatorname{tr}\Xi^{4}$ at $\varphi=0$ is
$\operatorname{tr}\Xi_{0}^{4}$, and the trace-dependent quartics $\lambda_3$ and $\lambda_4$ vanish at $\varphi=0$
because they carry a factor of $\operatorname{tr}\Xi$. So the effective potential is the traceless part of the same
potential, not a new one.

| object | before the freeze | after $r\to0$ |
|---|---|---|
| fluctuating components | $16$ | $15$ |
| frozen components | $0$ | $1$ (the trace) |
| quadratic term | $\mu_\Xi\operatorname{tr}\Xi_{0}^{2}+(\mu_\Xi+4\mu_s)\varphi^{2}$ | $\mu_\Xi\operatorname{tr}\Xi_{0}^{2}$ |
| quartic terms | four invariants | $\lambda_1\operatorname{tr}\Xi_{0}^{4}+\lambda_2(\operatorname{tr}\Xi_{0}^{2})^{2}$ |
| symmetry | $\mathrm{SU}(4)$ acting by conjugation | $\mathrm{SU}(4)$ acting on the traceless part |

**Why this is a split inside a row and not a deletion.** The mass row of the density is one row with two coefficients
on two invariants. The limit does not delete the row: it makes one of its two directions heavy. The row count is
eleven before and after, the constant count is ten before and after, and the vertex types are seven before and
after. What changes is which components fluctuate, and that is a statement about the *spectrum*, not about the
content.

**The comparison that fixes the point.** A case would set $\mu_s$ to zero and delete the $\mu_s$ term; the row's
coefficient would be fixed and the term would go. The limit sends the *ratio* to zero, which requires $\mu_s\to\infty$
and keeps the term. That is why the limit owes a remainder and the case owes none.

## The Other End Is a Symmetry

At $r=1$ the two eigenvalues coincide and something appears that the phase does not have at generic $r$: a larger
symmetry.

**The quadratic sector.** At $\mu_s=0$ the mass term is $\mu_\Xi\operatorname{tr}\Xi^{2}$, which is invariant under
$\Xi\to O\Xi O^{T}$ for $O\in\mathrm{O}(16)$ acting on the sixteen real components. The full symmetry of the mass term
is therefore $\mathrm{O}(16)$, not the $\mathrm{SU}(4)$ that acts by conjugation. The $\mathrm{SU}(4)$ is a subgroup,
and at $\mu_s=0$ the mass term does not see the difference.

**The quartics decide whether it survives.** $\lambda_1\operatorname{tr}\Xi^{4}$ and
$\lambda_2(\operatorname{tr}\Xi^{2})^{2}$ are $\mathrm{O}(16)$-invariant as well, because they are built from traces of
powers of $\Xi$ with no preferred direction. The other two,
$\lambda_3(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ and $\lambda_4(\operatorname{tr}\Xi)^{4}$, single out
the trace and break $\mathrm{O}(16)$ unless $\lambda_3=\lambda_4=0$. So what appears at $r=1$ is an accidental
$\mathrm{O}(16)$ of the *quadratic* sector, and whether the whole potential has it depends on two couplings the corpus
does not value.

**Why the symmetry is called accidental.** Nothing in the phase's construction asks for $\mathrm{O}(16)$. The group is
$\mathrm{SU}(4)$, the scalar is in $\mathbf{15}\oplus\mathbf{1}$, and the $\mathrm{O}(16)$ is a property of the
degenerate point only. It is accidental in the technical sense: it is not a symmetry of the content, it is a symmetry
of one value of one parameter. A reader who took it for a symmetry of the phase would be reading a limit's endpoint as
the theory.

**What the endpoint says about the corner.** A corner whose other end is a symmetry enhancement is a corner worth
naming, because the symmetry is a diagnostic: the ratio measures how far the phase is from the degenerate point. At
$r=1$ the fifteen and the one are indistinguishable; at $r=0$ they are infinitely distinguishable. The ratio is the
coordinate that interpolates between them.

## Why a Hierarchy Can Be Stated Here

The corpus is emphatic that above $M_{\mathrm{VR}}$ no parameter has a measured value, so no hierarchy can be
*measured*. That is true and it is not the same as saying no hierarchy can be *stated*.

**The statement.** The ratio $r$ is a parameter of the density. Saying $r\ll1$ is a statement about the phase's own
spectrum, not about a measurement: it says the trace direction is much heavier than the traceless ones. The phase
cannot say *how much* heavier, because it has no values, but it can say that the hierarchy is a one-parameter
statement with a definite meaning.

**The contrast with the Standard Model.** Below $M_{\mathrm{VR}}$ a hierarchy statement such as $m_e/m_t\ll1$ is a
statement about two measured numbers. Above $M_{\mathrm{VR}}$ the ratio is one parameter and the statement is about
the shape of the potential. The two are different kinds of claim: one is data, the other is a parameter's allowed
range.

**The one thing the statement buys.** It gives the phase a place where a hierarchy could be *derived* rather than
assumed, if a completion supplied $\mu_s$. A value of $\mu_s$ much larger than $\mu_\Xi$ would put the phase at the
small-$r$ end, and the effective theory there is the fifteen-component traceless matrix. That is the phase's only
candidate for a natural hierarchy, and it is a candidate because the ratio is a parameter, not because anything is
measured.

**What it does not buy.** It does not explain why $\mu_s$ should be large, and it does not predict $r$. The phase has
a slot for a hierarchy and no mechanism that fills it. The article's claim is about the slot.

## What This Article Adds

The corpus lists the trace-mode limit in the internal audit and names it in one line of the parameter discussion. No
article states what makes it different from the other eight: its small parameter is a parameter of the theory. This
one does, and it draws the consequences — the freeze of one direction inside a single row, the Born–Oppenheimer
reading, the degenerate endpoint with its accidental $\mathrm{O}(16)$, and the sense in which a hierarchy can be
stated above $M_{\mathrm{VR}}$ without being measured. It is the phase's only internal ratio, and the only corner
whose coordinate the density supplies.

## Notation

| symbol | meaning |
|---|---|
| $r$ | $\mu_\Xi/(\mu_\Xi+4\mu_s)$, the phase's only internal mass ratio |
| $\mu_\Xi$ | the common scalar mass, on the fifteen traceless directions |
| $\mu_s$ | the trace-direction mass shift; no value and no sign in the corpus |
| $\varphi$ | the trace direction, $\operatorname{tr}\Xi=2\varphi$ |
| $\Xi_{0}$ | the traceless part of the Hermitian scalar |
| $\mathrm{O}(16)$ | the accidental symmetry of the quadratic sector at $\mu_s=0$ |

## Further Reading

- [Two Thresholds in One Row: The Decoupling Limit Above $M_{\mathrm{VR}}$](two-thresholds-in-one-row-the-decoupling-limit-above-m-vr.html). The same two eigenvalues read by an energy instead of by their ratio.
- [The Mass Content Above $M_{\mathrm{VR}}$: Fifteen Zeros by Theorem, Two by Choice, and Two Masses by Parameter](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html). The two masses the ratio is made of.
- [The Primordial Potential: One Symmetric Minimum Above $M_{\mathrm{VR}}$](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The potential whose quartic sector decides whether the $\mathrm{O}(16)$ survives.
- [The Mean-Field Action Above $M_{\mathrm{VR}}$: One Quarter, Two Invariants and the Effective Potential at Large $N$](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html). The four quartics and the two invariants, before any freeze.
- [The Coefficients Above $M_{\mathrm{VR}}$: Fifteen Constants, One Gauge Parameter and One Angle Without a Row](the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html). The ledger in which the two masses are two of the ten.
- [The Particular Cases in the Primordial Phase, and What the Standard Model Adds](the-particular-cases-in-the-primordial-phase-and-what-the-standard-model-adds.html). Why the degenerate endpoint is a case and not a corner.
