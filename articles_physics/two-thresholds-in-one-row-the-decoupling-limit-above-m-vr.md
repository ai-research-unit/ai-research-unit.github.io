# __Two Thresholds in One Row: The Decoupling Limit Above $M_{\mathrm{VR}}$__

----> <a href="../articles_physics_simplified/two-thresholds-in-one-row-the-decoupling-limit-above-m-vr_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The decoupling limit is $E/\mu_\Xi\to0$ at fixed $\mu_\Xi$. In a theory with one scalar mass it would
be the textbook statement that the scalar is heavy and drops out, leaving the gauge and fermion sectors. The phase
does not have one scalar mass. It has two, produced by one row of the density. What does decoupling do when the
sector it removes is not degenerate?

**The claim.** The sixteen scalars sit at two eigenvalues: $\mu_\Xi$ fifteen times and $\mu_\Xi+4\mu_s$ once. So the
limit decouples in two steps, not one. Which step comes first is decided by the sign of $\mu_s$, and $\mu_s$ has no
value in the corpus, so the *order* is unknown while the existence of two thresholds is exact. The endpoint is not the
empty theory: it is the no-scalar case of this density plus the tower that matching induces behind it, and that is why
the decoupling limit is the only one of the nine whose effective field content differs from the density's.

**The answer.**

$$
\boxed{\;\mathrm{Spec}\,M^{2}_{\Xi}\big|_{\Xi=0}
=\underbrace{\{\mu_\Xi,\dots,\mu_\Xi\}}_{15}\ \cup\ \{\mu_\Xi+4\mu_s\},
\qquad
\frac{E}{\mu_\Xi}\to0\ \text{in two steps, in the order }\operatorname{sign}(\mu_s)\text{ fixes}\;}
$$

**What this article is not.** It is not a computation of the matching coefficients; the tower is named and not
evaluated. It is not a claim that $\mu_s$ has a value, or a sign, or a preferred one. It is not the high-temperature
limit, which also removes the scalars but does so with a bath rather than with an energy, and it is not the trace-mode
limit, which keeps the scalars and freezes one direction inside them.

**Standing.** Eleven rows, seven vertex types, ten constants. The two scalar masses $\mu_\Xi$ and $\mu_s$ are among the
ten and neither has a value; the four quartics are among the ten and none has a value either. The limit $E/\mu_\Xi\to0$
uses only $\mu_\Xi$, which is a parameter of the density, and it is admitted because the direction is $\mu_\Xi\to\infty$
at fixed content — a parameter sent to infinity, which leaves the row count fixed, rather than a parameter sent to
zero, which deletes a row. The quartics are held. Nothing below prints a number; the article's content is a structure.

## One Row, Two Eigenvalues

The scalar potential's quadratic part is one row of the density and two invariants.

$$
V_{2}=\mu_\Xi\operatorname{tr}\Xi^{2}+\mu_s\bigl(\operatorname{tr}\Xi\bigr)^{2}.
$$

The two invariants are not independent on a Hermitian matrix, because the trace and the traceless part are orthogonal
under the trace inner product. Write

$$
\Xi=\Xi_{0}+\frac{\varphi}{2}\mathbb{1},
\qquad
\operatorname{tr}\Xi_{0}=0,
\qquad
\operatorname{tr}\Xi^{2}=\operatorname{tr}\Xi_{0}^{2}+\varphi^{2},
\qquad
\bigl(\operatorname{tr}\Xi\bigr)^{2}=4\varphi^{2}.
$$

Substituting gives the potential as a sum of two independent quadratics.

$$
V_{2}=\mu_\Xi\operatorname{tr}\Xi_{0}^{2}+\bigl(\mu_\Xi+4\mu_s\bigr)\varphi^{2}.
$$

That is the whole content of the title. The traceless block is fifteen real components at one mass; the trace
direction is one real component at another; and the shift is exactly $4\mu_s$, because the trace of the identity in
four dimensions is four and the square of the trace is sixteen, four of which are the identity's own norm.

| direction | real components | coefficient in $V_{2}$ | eigenvalue |
|---|---|---|---|
| traceless, $\Xi_{0}$ | $15$ | $\mu_\Xi$ | $\mu_\Xi$ |
| trace, $\varphi$ | $1$ | $\mu_\Xi+4\mu_s$ | $\mu_\Xi+4\mu_s$ |
| total | $16$ | — | two values |

**The count closes.** Fifteen and one is sixteen, and the potential has no other quadratic invariant. So the
sixteen scalars cannot be degenerate unless $\mu_s=0$, and $\mu_s=0$ is itself the trace-mode limit's endpoint, which
is a different article's subject.

**Why the two eigenvalues are one row.** The density has one mass row for the traceless direction and one for the
trace; they are written as two coefficients $\mu_\Xi$ and $\mu_s$ on two invariants, and they are physically one
sector. The pair is the phase's only internal mass ratio, and the next article is about it. Here the pair is used the
other way round: as the reason a single limit has two thresholds.

## Which Step Comes First

A threshold is crossed when the energy falls below an eigenvalue. Two eigenvalues mean two crossings, and the order is
the order of the eigenvalues, which is the sign of $\mu_s$.

| sign of $\mu_s$ | trace eigenvalue against $\mu_\Xi$ | first frozen as $E$ falls | second frozen | vacuum $\Xi=0$ stable? |
|---|---|---|---|---|
| $\mu_s>0$ | $\mu_\Xi+4\mu_s>\mu_\Xi$ | trace direction at $\mu_\Xi+4\mu_s$ | fifteen traceless at $\mu_\Xi$ | yes, if $\mu_\Xi>0$ |
| $\mu_s=0$ | degenerate | all sixteen together | nothing left | yes, if $\mu_\Xi>0$ |
| $\mu_s<0$ | $\mu_\Xi+4\mu_s<\mu_\Xi$ | fifteen traceless at $\mu_\Xi$ | trace direction at $\mu_\Xi+4\mu_s$ | yes, if $\mu_\Xi+4\mu_s>0$ |

The last column is the condition the corpus's symmetric minimum already requires. The potential at $\Xi=0$ is a
minimum only if both eigenvalues are positive, so $\mu_\Xi>0$ and $\mu_\Xi+4\mu_s>0$. That is a constraint on the sign
of $\mu_s$ but not a value: $\mu_s$ may be positive, zero, or negative down to $-\mu_\Xi/4$, and all three cases leave
$\Xi=0$ the vacuum. The corpus states the vacuum and does not state which case it is in.

**What is exact and what is not.** The existence of two thresholds is exact: it follows from the decomposition and
from $\mu_s\neq0$. The order is not exact, because the sign of $\mu_s$ is not known. This is the peculiar status of a
limit whose *structure* is a theorem and whose *sequence* is a symbol.

**Why the order matters physically.** If the trace direction freezes first, there is an intermediate regime in which
the matrix is constrained to be traceless and fifteen scalars still fluctuate. If the traceless directions freeze
first, the intermediate regime is one scalar — the trace mode — with the matrix otherwise pinned at zero. The two
intermediate theories have different field content, different symmetry, and different dimension-six operators. So the
unknown sign is not a cosmetic gap: it changes what the effective theory is between the thresholds.

## The Endpoint Is a Case Plus a Tower

The endpoint of $E/\mu_\Xi\to0$ is often described as "the scalars are gone". That is the beginning of the description
and not the end of it.

**The case.** Removing the scalars from the eleven-row density leaves the connection and fermion rows standing: at
leading order two rows, three vertex types and one constant. The three types are the gauge cubic, the gauge quartic
and the gauge-fermion vertex; the one constant is $g_4$. That is the no-scalar case, and it is a case of *this*
density, not a second theory.

**The tower.** Integrating out a heavy field does not simply delete it. It leaves behind local operators built from
the light fields, suppressed by powers of the heavy mass. Here the heavy fields are the scalars, so the induced
operators are four-fermion operators $\bar\xi\xi\bar\xi\xi$ and mixed operators built from fermion bilinears, all at
dimension six, with coefficients fixed by the matching. The tower is the *remainder* the corner owes, and it is a
tower rather than a number because the effective theory's operator list is longer than the density's row list.

**Why this is still a limit and not a second origin.** A second origin would arrive with a new parameter list. This
arrives with the same ten constants and a remainder: the four-fermion coefficients are functions of $\mu_\Xi$, $\mu_s$
and the Yukawa numbers, not new parameters. The corpus's matching article makes the general point — a matching is one
computation read twice — and the decoupling limit is that statement with the heavy scale sent to infinity.

**What the tower costs.** Every operator in it is suppressed by $1/\mu_\Xi^{2}$ at dimension six and by higher powers
above. At energies well below $\mu_\Xi$ the tower is negligible; at energies comparable to $\mu_\Xi$ it is not, and
that is the boundary of the limit. The suppression is the limit's error, and it is symbolic because $\mu_\Xi$ has no
value.

## The One of Nine Whose Content Moves

The nine limits split by one question: is the field list held? Eight answer yes. This one answers no.

| limit | small parameter | field list held? | what moves |
|---|---|---|---|
| classical | $\varepsilon_{\mathrm{cls}}\to0$ | yes | the loops, not the fields |
| short-wavelength | $\varepsilon_{\mathrm{ad}}\to0$ | yes | the amplitude's second derivative |
| low-energy | $p/\Lambda\to0$ | operators, not fields | the operator list |
| mean-field | $1/N\to0$ | yes | the quantum potential |
| strong-coupling | $1/g_4\to0$ | yes | the expansion |
| decoupling | $E/\mu_\Xi\to0$ | **no: the scalars leave** | the effective content |
| trace-mode | $\mu_\Xi/(\mu_\Xi+4\mu_s)\to0$ | yes | one direction's fluctuations |
| high-temperature | $\mu_\Xi/T\to0$ | effectively no, by a bath | the vacuum |
| homogeneous | $\partial^{2}/m^{2}\to0$ | yes | $Z(\rho)$ |

The low-energy limit moves operators and keeps fields; the high-temperature limit removes the vacuum by a thermal
average; the decoupling limit removes fields by an energy. Only the third is a change of *effective content* at fixed
temperature and fixed vacuum.

**The objection, and three answers.** The objection is that a ratio whose theory-side quantity is a parameter, and
whose endpoint is reached by matching, is exactly what the corpus refuses elsewhere. It refuses HQET above
$M_{\mathrm{VR}}$ because there is no massive fermion, and it refuses a de-gauging ray because there is no scale to
hold. The answers:

- *Direction.* $E/\mu_\Xi\to0$ sends $\mu_\Xi\to\infty$. A parameter sent to infinity leaves the count fixed; a
  parameter sent to zero deletes a row. The mass is present and large, and the ten constants are the same ten.
- *A different count.* The HQET refusal is a statement that there is no massive fermion to integrate out. Here there
  are sixteen massive scalars, and the count that refused HQET does not apply.
- *The endpoint is a case.* The scalar rows are deleted from the same eleven, the constants that remain are the same
  constants, and the induced tower is the remainder a corner owes. A matching that produced a different parameter list
  would be a second origin; this produces a case plus a tower.

**What remains true and is not hidden.** The decoupling limit would fail a test written "the field list is held".
That is the wrong test for a corner — the low-energy limit changes the operator list and the thermal limit changes
the vacuum — and the admission test is written to say which part of the content is held. Here the answer is: the
algebra, the constants and the vacuum are held; the effective content is derived.

## What the Limit Cannot Say

**It cannot order the thresholds.** The sign of $\mu_s$ is not in the corpus, so neither is the sequence. A reader who
wants to know whether the trace direction or the fifteen freezes first must supply a measurement the phase does not
have.

**It cannot print a number.** The error is $(E/\mu_\Xi)^{2}$, symbolic. The tower's coefficients are functions of
parameters with no values. The only number in the article is the count sixteen, and the count is exact.

**It cannot decide the intermediate theory.** The content between the thresholds depends on the order, so it depends
on the unknown sign. The article can say there are two thresholds and cannot say what sits between them.

**It cannot be reached by any value of a constant.** Sending $\mu_\Xi$ to infinity is a limit on a ratio, not a value
of a coefficient; a case would fix a coefficient and delete a row. This is why the move is a corner and not a case,
and why it owes a remainder rather than nothing.

## The Two Intermediate Theories, Side by Side

The sequence matters because the two intermediate regimes are different theories and not two names for one.

**The traceless regime.** If the trace direction freezes first, the matrix is constrained to be traceless and fifteen
real scalars still fluctuate. The covariant derivative acts on them through the full $\mathrm{SU}(4)$ connection, so
they are charged: they transform in the adjoint minus the trace, fifteen-dimensional, and every gauge vertex of the
density that used the matrix still exists.

**The singlet regime.** If the fifteen freeze first, the matrix is pinned at zero and only the trace mode survives. Its
covariant derivative is ordinary, because the connection is traceless and commutes with the identity:

$$
D_{\mu}\left(\frac{\varphi}{2}\mathbb{1}\right)=\frac{\partial_{\mu}\varphi}{2}\mathbb{1},
$$

so the surviving scalar is gauge-neutral. It keeps a quartic coupling, from $\mathrm{Tr}\,\Xi^{4}$ evaluated at
$\Xi=(\varphi/2)\mathbb{1}$, which is $\varphi^{4}/4$, and it has no gauge vertex at all.

| intermediate theory | light scalars | symmetry of the constraint | charged under $\mathrm{SU}(4)$? | gauge vertices left |
|---|---|---|---|---|
| trace frozen first | $15$, traceless | $\mathrm{SU}(4)$ conjugation | yes, adjoint minus trace | all of them |
| fifteen frozen first | $1$, the trace | $\mathrm{SU}(4)$ conjugation, matrix at zero | no | none for the scalar |

**What the table says about the corpus's wording.** The row's statement that the phase's effective content "differs
from the density's" is true in both sequences, and for different reasons: in the first, the density's scalar sector
survives with a constraint; in the second, the density's scalar sector is replaced by a neutral singlet. Only the
first is a truncation of the density. The second is a truncation plus a projection onto a direction the density does
not single out.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Why the singlet is the stranger case.** A gauge-neutral scalar at $8.17\times10^{-15}$ is nearly invisible: it has no
gauge vertex, so it communicates with the rest of the theory only through the quartic couplings and, at the loop
level, through the trace of the stress tensor. The corpus's fluid articles treat exactly this object in the
force-free case, and the reader who wants the singlet's phenomenology should go there. What this article needs from it
is only the count: one light real scalar, no gauge vertex.

## Where the Tower Comes From

The endpoint of the limit is not the density with rows deleted. It is the density with rows deleted plus everything
the deletion induces, and the induced terms are local operators of dimension six.

**The matching, at tree level.** Integrate out a scalar of mass $m$ that couples with strength $y$ to a light field.
The propagator at low momentum is $1/(p^{2}-m^{2})\to-1/m^{2}$ plus corrections in $p^{2}/m^{2}$, so each exchange
becomes a local four-point (or two-point) vertex suppressed by $1/m^{2}$. That is the whole mechanism, and it needs no
loop.

| induced operator | how it arises | coefficient scale | dimension |
|---|---|---|---|
| $(\bar\xi\xi)^{2}$ | scalar exchange between two fermion bilinears | $y^{2}/m^{2}$ | six |
| $(\bar\xi\xi)\,\mathrm{Tr}\,\Xi^{2}$ | mixed exchange with one heavy, one light insertion | $y\lambda/m^{2}$ | six |
| $(\partial\Xi)^{2}\,\mathrm{Tr}\,\Xi^{2}$ | derivative exchange among the light scalars | $\lambda^{2}/m^{2}$ | six |
| $\mathrm{Tr}\,\Xi^{6}$ | three heavy insertions contracted | $\lambda^{3}/m^{2}$ | six |

**Why every entry is dimension six.** The heavy field is a scalar, so its propagator is $1/m^{2}$ at leading order and
carries no index; each induced term therefore has the dimension of the operators it multiplies plus two. Since the
light operators in the phase's density are dimension four, the tower is dimension six throughout. That is a property
of integrating out a scalar at tree level, and it is the reason the tower is a *tower* and not a scattered list.

**What the tower is not.** It is not the derivative cut's four operators. The derivative cut truncates the density at
dimension four and prices the omission by $(E/\Lambda)^{2}$; the tower is what the density *generates* when a row is
removed, and it is computable in principle once $m$ is known — which, for $\mu_\Xi$, it is not. The two are
different objects with different
status: one is an ignorance, the other is a calculation one has chosen not to do.

**The consequence for the row's claim.** The claim that this is the only one of the nine whose effective content
differs from the density's is therefore a statement about the *endpoint*, and the tower is why. A limit that deleted
a row and generated nothing would leave a smaller density. A limit that deletes a row and generates a tower leaves a
density plus an appendix, and the appendix is not in the eleven rows.

## Why the Sequence Changes the Operator List

If the sign of $\mu_s$ is unknown, the operator list is unknown in a way that is stronger than an ordering of two
steps.

**The insertions differ.** In the traceless sequence, the heavy field that is integrated out is the trace mode
$\varphi$, and it couples to the light fields only through $\mathrm{Tr}\,\Xi^{2}=\varphi^{2}/4+\mathrm{Tr}\,\tilde\Xi^{2}$.
So the induced operators carry $\mathrm{Tr}\,\tilde\Xi^{2}$ insertions — gauge-invariant, but built from the traceless
matrix. In the singlet sequence, the heavy fields are the fifteen, and what is integrated out is a matrix-valued field,
so the induced operators carry $\mathrm{Tr}\,(\cdots\tilde\Xi)$ structures with colour indices contracted in the
adjoint.

**A concrete difference.** The operator $(\bar\xi\xi)\,\mathrm{Tr}\,\Xi^{2}$ exists in both sequences. Its coefficient
is $y\lambda/m_{\varphi}^{2}$ in the first and $y\lambda/m_{15}^{2}$ in the second, and the two masses are different
numbers. So the *same* operator arrives with a different coefficient, and the difference is not a correction: it is
the whole coefficient, because there is no leading term to correct.

**A difference that is not a coefficient.** In the traceless sequence the induced $(\partial\Xi)^{2}\mathrm{Tr}\,\Xi^{2}$
carries derivatives of the fifteen light scalars; in the singlet sequence the analogous term is
$(\partial\varphi)^{2}\varphi^{2}$, which involves a single field and therefore reduces, after the equation of motion, to
a renormalisation of the singlet's own kinetic and quartic terms. So one sequence's operator couples two different
sectors and the other's does not. The lists are not the same list with different numbers in it.

**What the article can and cannot say.** It can say that the sequence changes the list, and it can exhibit the
mechanism. It cannot say which list the phase has, because that requires the sign of $\mu_s$. So the row's endpoint is
a *set* of two theories, and the article's honest statement is that the phase's own content does not choose between
them.

## What the Limit Owes

The limit has a remainder like every other, and its peculiarity is that the remainder is a sum.

**Two remainders, not one.** The expansion of the free energy in $E/\mu$ gives a term for each eigenvalue, so the
remainder is

$$
\left(\frac{E}{\mu_\Xi}\right)^{2}+c\left(\frac{E}{\mu_\Xi+4\mu_s}\right)^{2},
$$

with $c$ a coefficient the corpus does not compute. If $\mu_s$ is positive the second term is smaller and the first
dominates; if $\mu_s$ is negative the second is larger and dominates. So even the *size* of the remainder depends on
the unknown sign.

**Why it is symbolic.** $\mu_\Xi$ has no value, so neither term can be evaluated. The remainder is a shape:
$(E/\mu)^{2}$ is the shape of a dimension-six correction, and the article can say no more about its size than the
particular-cases article can about any other.

**The one thing the remainder does tell us.** It tells us the limit is a *low-energy* limit in the technical sense:
the corrections are ordered by powers of the ratio, so the endpoint theory is the leading term and the tower is the
first correction. A limit whose remainder did not organise this way would not be an effective-theory limit at all.

**Why the limit does not commute with the loop.** Integrating out a heavy field and then computing loops is not the
same as computing loops and then integrating out, beyond leading order in the ratio. The corpus does not compute the
difference, and this article does not either. What it can say is that the difference is of the same order as the
tower's coefficients — dimension six — so a reader who wants the endpoint theory's loop corrections must match at the
threshold and not simply delete the row.

## What This Article Adds

The corpus states the two eigenvalues in the mass content and states the decoupling limit in the internal audit. No
article joins them. This one does, and the join is the whole claim: one row of the density produces two thresholds,
the order of the crossings is the sign of a mass the phase does not value, the intermediate theory differs depending
on that sign, and the endpoint is the no-scalar case plus a dimension-six tower. It is the only one of the nine
limits whose effective content is not the density's, and that is not a defect of the limit. It is what a decoupling
limit is for.

## Notation

| symbol | meaning |
|---|---|
| $\mu_\Xi$ | the common scalar mass, on the fifteen traceless directions |
| $\mu_s$ | the trace-direction mass shift, entering as $\mu_\Xi+4\mu_s$; no value in the corpus |
| $\Xi_{0}$ | the traceless part of the Hermitian scalar |
| $\varphi$ | the trace direction, $\operatorname{tr}\Xi=2\varphi$ |
| $E$ | the energy of the process being decoupled |
| tower | the dimension-six operators induced by integrating out the scalars |

## Further Reading

- [The Mass Content Above $M_{\mathrm{VR}}$: Fifteen Zeros by Theorem, Two by Choice, and Two Masses by Parameter](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html). The two eigenvalues and the reason neither has a value.
- [The Primordial Potential: One Symmetric Minimum Above $M_{\mathrm{VR}}$](the-primordial-potential-one-symmetric-minimum-above-m-c.html). Why $\Xi=0$ is the vacuum, and the positivity the two-step story requires.
- [The Only Ratio the Phase Owns](the-only-ratio-the-phase-owns.html). The companion article on $\mu_\Xi/(\mu_\Xi+4\mu_s)$.
- [Matching Is One Computation Read Twice: Why the Tower Adds No Parameter](matching-is-one-computation-read-twice-why-the-tower-adds-no-parameter.html). The general statement the induced tower is an instance of.
- [The Mean-Field Action Above $M_{\mathrm{VR}}$: One Quarter, Two Invariants and the Effective Potential at Large $N$](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html). The same two invariants, read at large $N$ instead of at low energy.
- [The Particular Cases in the Primordial Phase, and What the Standard Model Adds](the-particular-cases-in-the-primordial-phase-and-what-the-standard-model-adds.html). The case-versus-approximation distinction the endpoint relies on.
