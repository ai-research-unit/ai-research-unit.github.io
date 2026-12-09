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
| classical | $\varepsilon_{\mathrm{cls}}\to0$ | a solution's loops | the constant, not the value |
| short-wavelength | $\varepsilon_{\mathrm{ad}}\to0$ | a solution's variation | no: it is a velocity |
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
$\Xi_{\mathrm{scl}}=0$. So the matrix is constrained to be traceless, and fifteen real components remain.

**What $r=1$ means.** The shift $4\mu_s$ vanishes, the two eigenvalues coincide, and all sixteen components have the
same mass. Nothing is frozen and nothing is heavy.

## Freezing One Direction

The limit is a Born–Oppenheimer split, and the analogy is exact enough to be worth stating.

**The split.** In the Born–Oppenheimer approximation a molecule's heavy nuclei are fixed while the light electrons
adjust. Here the heavy coordinate is $\Xi_{\mathrm{scl}}=\tfrac12\operatorname{tr}\Xi$ and the light coordinates are the fifteen
traceless components. As $r\to0$ the heavy coordinate's mass goes to infinity, so its kinetic and fluctuation terms
are suppressed by $1/(\mu_\Xi+4\mu_s)$, and it is pinned at its minimum while the fifteen adjust to the pinned value.

**What the light fields see.** The potential's quartic terms, evaluated at $\Xi_{\mathrm{scl}}=0$, become a potential on the
traceless matrix alone. The quartics do not delete: $\operatorname{tr}\Xi^{4}$ at $\Xi_{\mathrm{scl}}=0$ is
$\operatorname{tr}\Xi_{0}^{4}$, and the trace-dependent quartics $\lambda_3$ and $\lambda_4$ vanish at $\Xi_{\mathrm{scl}}=0$
because they carry a factor of $\operatorname{tr}\Xi$. So the effective potential is the traceless part of the same
potential, not a new one.

| object | before the freeze | after $r\to0$ |
|---|---|---|
| fluctuating components | $16$ | $15$ |
| frozen components | $0$ | $1$ (the trace) |
| quadratic term | $\mu_\Xi\operatorname{tr}\Xi_{0}^{2}+(\mu_\Xi+4\mu_s)\Xi_{\mathrm{scl}}^{2}$ | $\mu_\Xi\operatorname{tr}\Xi_{0}^{2}$ |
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

## The Ratio as a Ratio of Eigenvalues

The ratio is not an analogy to a spectrum. It is the spectrum's own ratio, written in the two coefficients the density
happens to use.

**The two eigenvalues.** Write the matrix as $\Xi=\tilde\Xi+(\Xi_{\mathrm{scl}}/2)\mathbb{1}$ with $\tilde\Xi$ traceless. The mass
term is $\mu_\Xi\operatorname{tr}\Xi^{2}+\mu_s(\operatorname{tr}\Xi)^{2}$, and on the two directions it gives

$$
m_{15}^{2}=\mu_\Xi,\qquad m_{1}^{2}=\mu_\Xi+4\mu_s ,
$$

so the ratio is $r=m_{15}^{2}/m_{1}^{2}$ in the squared masses, and $r=\mu_\Xi/(\mu_\Xi+4\mu_s)$ in the coefficients.

| $\mu_s$ | $m_{15}^{2}$ | $m_{1}^{2}$ | $r$ | which limit is available |
|---|---|---|---|---|
| $\mu_s\to+\infty$ | $\mu_\Xi$ | $\to\infty$ | $\to0$ | the ratio limit, trace frozen |
| $\mu_s=0$ | $\mu_\Xi$ | $\mu_\Xi$ | $1$ | none: degenerate |
| $-\mu_\Xi/4<\mu_s<0$ | $\mu_\Xi$ | $<\mu_\Xi$ | $>1$ | none: the ratio exceeds one |
| $\mu_s\to-\mu_\Xi/4$ | $\mu_\Xi$ | $\to0$ | $\to\infty$ | the reciprocal limit, traceless frozen |

**What the table shows.** Only one side of $\mu_s=0$ runs the limit the row names. On the other side the ratio exceeds
one and the natural small parameter is its reciprocal, $1/r$, which sends the *fifteen* to infinite mass and leaves the
singlet. So the phase has two ratio limits, and they are mirror images: which one is available is the sign of
$\mu_s$, again.

**Why the squared mass is the right variable.** The propagator is $1/(p^{2}-m^{2})$, so the expansion is in
$p^{2}/m^{2}$ and the natural small parameter is the ratio of squared masses. Writing $r$ in the coefficients and
then using it as a mass ratio is legitimate only because both masses are linear in the same two parameters, but the
reader should keep the two expressions apart: $r=\mu_\Xi/(\mu_\Xi+4\mu_s)$ is a ratio of *coefficients*, and it equals
$m_{15}^{2}/m_{1}^{2}$ only because the coefficients are the squared masses.

**The stability condition, read as a statement about $r$.** The vacuum $\Xi=0$ is stable exactly when both squared
masses are positive: $\mu_\Xi>0$ and $\mu_\Xi+4\mu_s>0$. In terms of the ratio that is $r>0$ together with
$1+4\mu_s/\mu_\Xi>0$, so the allowed band is $r\in(0,1)$ on the positive-$\mu_s$ side and $r\in(1,\infty)$ on the
negative side, with the degenerate point at $r=1$ on the boundary between them and the endpoint $r\to0$ reached only
as $\mu_s\to+\infty$.

## What the Freeze Costs: The Back-Reaction

A Born–Oppenheimer split is never free. The heavy coordinate is not frozen; it is *fast*, and its fluctuation corrects
what the light fields see.

**The size of the correction.** Integrate out $\Xi_{\mathrm{scl}}$ at one loop and the light fields' potential acquires a term
proportional to $\ln(m_{1}^{2}/\mu^{2})$ multiplied by the heavy mass squared — a constant, since $m_{1}$ does not
depend on the light fields at this order. The first *field-dependent* correction is suppressed by $1/m_{1}^{2}$, which
is $r/m_{15}^{2}$: one power of the ratio, not two.

**Why one power and not two.** The frozen coordinate's fluctuation is Gaussian with width $1/m_{1}$, and its coupling
to the light fields is a cubic vertex of strength $\lambda\Xi_{\mathrm{scl}}\operatorname{tr}\tilde\Xi^{2}$. A single exchange
therefore costs one propagator, $1/m_{1}^{2}$, and no loop. That is the same tree-level matching that generates the
tower of the decoupling article, and it is the honest price of the split.

| what the freeze costs | order in $r$ | depends on the light fields? | in the corpus? |
|---|---|---|---|
| heavy zero-point energy | $r^{0}$ | no | named as a constant |
| one-exchange correction to the light potential | $r$ | yes | not computed |
| two-exchange correction | $r^{2}$ | yes | not computed |

**What the article owes and does not pay.** The corpus states the ratio limit and does not state its remainder. The
remainder is $\mathcal{O}(r)$, not $\mathcal{O}(r^{2})$, and a reader who assumes the usual "error is the square of the
small parameter" would be wrong here. The reason is structural: the frozen coordinate couples linearly to the light
sector, so its first correction is a single exchange and not a double one.

**Why this is still a limit and not a case.** Because $r$ is a ratio and the correction vanishes as $r\to0$ rather
than being set to zero. A case would put $\mu_s=0$, delete the term, fix the ratio at one, and owe nothing. The limit
keeps the term and owes $r$.

## Why No Second Ratio Runs a Limit

The phase has four quartic couplings and two masses, so it has many ratios. Only one of them can freeze a direction,
and it is worth saying why.

**A ratio of couplings makes a term small; it does not make a field heavy.** Send $\lambda_{3}/\lambda_{1}\to0$ and the
term $\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ becomes negligible. Nothing is integrated out: all
sixteen components still fluctuate, and the result is a potential with one fewer term, not a theory with one fewer
field. So a coupling ratio is a *perturbative* parameter — the loop's $\alpha_4/\pi$ is one — and not a
*directional* one.

**A ratio of masses to a scale freezes a direction.** Send $E/\mu_\Xi\to0$ and the scalars leave the spectrum; that is
the decoupling limit. Send $\mu_\Xi/\mu_{1}\to0$ and the trace direction leaves; that is this row. Both are ratios in
which the numerator is an energy and the denominator a mass, and both change *which fields fluctuate*.

**The dichotomy, in one line.** A small parameter either multiplies a term in the action or divides a mass in a
propagator. Only the second kind changes the field content, which is why the corpus's list of nine limits contains
exactly one ratio of two masses and several ratios of the first kind.

**What that says about "the only ratio the phase owns".** It is the only one of the nine whose small parameter is a
number the content fixes, and it is also the only one whose small parameter is a ratio of two masses. The two
statements are the same statement seen from two sides: a mass ratio is what a theory owns, and an energy ratio is what
a process supplies.

## The Order the Two Limits Come In

This row's ratio and the decoupling ratio belong to the same mass content, and they do not commute.

**The two orders.** Send $r\to0$ first: the trace direction freezes, fifteen scalars remain, and the decoupling limit
in $E/\mu_\Xi$ then has *one* threshold. Send $E/\mu_\Xi\to0$ first: both eigenvalues are crossed, and the trace
direction's freezing is one of two steps. Same endpoints, different intermediate theories, and the difference is
exactly whether the first step was a ratio limit or a decoupling.

| order taken | intermediate | endpoint | remainder |
|---|---|---|---|
| $r\to0$ then $E\to0$ | $15$ scalars, trace frozen | gauge and fermion rows plus tower | $\mathcal{O}(r)+\mathcal{O}((E/\mu_\Xi)^{2})$ |
| $E\to0$ then $r\to0$ | nothing: both frozen together | the same endpoint | the same two terms, in the other order |

**Why the commutator matters.** An article that wants the endpoint's *coefficients* must know which order was taken,
because the tower's coefficients are computed at the first matching and corrected at the second. Since the corpus does
not compute the tower, the point is structural here: the two limits are two different computations, and the corpus's
list counts them as two.

**The one thing the order cannot change.** The endpoint is the same theory either way, because both limits end with
all sixteen scalars at infinite mass. So the ratio limit is *about the path*, and the endpoint is about the
destination. That is the cleanest statement of what a corner is: a path with a remainder, whose endpoint is a case.

**Why the corpus can list this limit at all.** Because listing it needs only the ratio and the two masses. It does not
need the value of either, does not need the sign of $\mu_s$ to *name* the limit (though it needs the sign to say which
mirror image one is in), and does not need the tower. A limit whose statement costs nothing but two symbols is a limit
the phase can state about itself, and that is the sense in which it is the one ratio the phase owns.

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
| $\Xi_{\mathrm{scl}}$ | the trace direction, $\operatorname{tr}\Xi=2\Xi_{\mathrm{scl}}$ |
| $\Xi_{0}$ | the traceless part of the Hermitian scalar |
| $\mathrm{O}(16)$ | the accidental symmetry of the quadratic sector at $\mu_s=0$ |

## Further Reading

- [Two Thresholds in One Row: The Decoupling Limit Above $M_{\mathrm{VR}}$](two-thresholds-in-one-row-the-decoupling-limit-above-m-vr.html). The same two eigenvalues read by an energy instead of by their ratio.
- [The Mass Content Above $M_{\mathrm{VR}}$: Fifteen Zeros by Theorem, Two by Choice, and Two Masses by Parameter](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html). The two masses the ratio is made of.
- [The Primordial Potential: One Symmetric Minimum Above $M_{\mathrm{VR}}$](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The potential whose quartic sector decides whether the $\mathrm{O}(16)$ survives.
- [The Mean-Field Action Above $M_{\mathrm{VR}}$: One Quarter, Two Invariants and the Effective Potential at Large $N$](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html). The four quartics and the two invariants, before any freeze.
- [The Coefficients Above $M_{\mathrm{VR}}$: Fifteen Constants, One Gauge Parameter and One Angle Without a Row](the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html). The ledger in which the two masses are two of the ten.
- [The Particular Cases in the Primordial Phase, and What the Standard Model Adds](the-particular-cases-in-the-primordial-phase-and-what-the-standard-model-adds.html). Why the degenerate endpoint is a case and not a corner.
