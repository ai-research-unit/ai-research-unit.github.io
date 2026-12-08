# __The Limit the One Computed Number Lives In__

----> <a href="../articles_physics_simplified/the-limit-the-one-computed-number-lives-in_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The phase has one computed quantum number: the coefficient $0.0570\,\lambda_1^{2}$ on
$\rho^{4}\ln\rho^{2}$ in the one-loop potential. Every other number in the phase is either imported, counted, or
symbolic. A number used that heavily ought to come with a statement of the approximation it was computed in. Which
limit is that, and what is its error?

**The claim.** The number lives in the homogeneous limit, $\partial^{2}/m^{2}\to0$. That limit keeps $V(\rho)$ to all
orders in $\rho$ and drops only $Z(\rho)$, the field-dependence of the kinetic normalisation. It is *not* the
derivative cut: the cut truncates at dimension four and therefore keeps $Z(\rho)$, which is a dimension-four object,
while the homogeneous limit drops $Z(\rho)$'s field dependence and keeps every power of $\rho$ in the potential.
Inside the homogeneous limit the coefficient is exact, because a constant background is exactly the assumption under
which the Hessian was computed. The limit's error on that coefficient is nowhere stated in the corpus.

**The answer.**

$$
\boxed{\;V_{\mathrm{eff}}(\rho)=V(\rho)+0.0570\,\lambda_1^{2}\,\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}}
+O\!\left(\frac{\partial^{2}}{m^{2}}\right),
\qquad
\text{keep }V(\rho)\text{ to all orders},\ \text{drop }Z(\rho)\;}
$$

**What this article is not.** It is not the one-loop calculation; the Hessian, its diagonalisation and the coefficient
$0.0570$ are the one-loop potential article's, and they are cited and not re-derived. It is not the derivative cut's
article, although the two limits are compared. It is not a claim that the limit's error is small; it is a claim that
the error is unstated, and that the difference matters.

**Standing.** Eleven rows, seven vertex types, ten constants. The coefficient is built from $\lambda_1$, one of the
four quartics, and $\lambda_1$ has no value; the number $0.0570$ is the coefficient of the logarithm and is
scheme-independent. The background is the identity direction $\Xi_{0}=(\rho/2)\mathbb{1}$, the phase's most symmetric
point. $\mu_\Xi$ and $\mu_s$ do not enter the coefficient; they enter the mass at which the logarithm is evaluated,
and the scheme removes the constant and the $-\tfrac32$.

## Two Truncations That Look Alike

The derivative cut and the homogeneous limit both drop terms with derivatives, and it is easy to use one's name for
the other's work. They truncate different axes.

| | derivative cut | homogeneous limit |
|---|---|---|
| small parameter | $p/\Lambda$ | $\partial^{2}/m^{2}$ |
| coordinate | mass dimension | derivative order per field |
| what it keeps | every operator of dimension $\le4$ | $V(\rho)$ to all orders in $\rho$ |
| what it drops | every operator of dimension $>4$ | $Z(\rho)$'s field dependence, and higher derivatives |
| does it keep $Z(\rho)$? | yes: it is dimension four | no: it multiplies $(\partial\rho)^{2}$ |
| endpoint | a truncated density | a constant background |

The table's middle rows are the article. $Z(\rho)$ is a dimensionless function of the field multiplying the
dimension-four operator $(\partial\rho)^{2}$. The derivative cut counts dimension, so it keeps $Z(\rho)$ in full. The
homogeneous limit counts derivatives per field, so it drops $Z(\rho)$'s field dependence and keeps only its value at
the background. One limit's kept term is the other's dropped term, and neither is a correction to the other.

**Why the confusion is natural.** Both are called "the derivative expansion" in some of the literature, and both are
used to reduce an effective action to a potential. The difference is what one wants the potential *for*: the cut wants
the density's operator list at low energy, and the homogeneous limit wants the potential's coefficient at a constant
background. The first is a statement about the theory's content; the second is a statement about a configuration.

**What the derivative cut does with the potential.** It keeps the quartic terms, because they are dimension four, and
it drops the dimension-six terms. It does not drop the $\rho$-dependence of the quartics; that would be a different
move. So the cut leaves $V(\rho)$ exact *at dimension four* and truncates above, while the homogeneous limit leaves
$V(\rho)$ exact *at all dimensions* and truncates in derivatives. The two are orthogonal.

## What $Z(\rho)$ Is

The one-loop effective action, before any limit, has the shape

$$
\Gamma[\rho]=\int d^{4}x\left[-V_{\mathrm{eff}}(\rho)+\tfrac12 Z(\rho)\,(\partial\rho)^{2}
+W(\rho)\,(\partial\rho)^{4}+\cdots\right],
$$

with $Z$ dimensionless and field-dependent. The first term is the potential, the second is the kinetic normalisation,
and the dots are higher-derivative operators.

**What $Z(\rho)$ does.** It makes the kinetic term non-canonical: the speed of a small fluctuation around the
background depends on where the background sits. A canonically normalised field would have $Z=1$; here $Z=1+c\ln(\rho/\mu)+\cdots$
at one loop, and the logarithm is the same one that appears in the potential.

**Why the homogeneous limit drops it and not the potential.** At a strictly constant background every derivative
vanishes, so every term with a derivative vanishes, and the potential is all that is left. But the limit is used to
*read* the potential's coefficient, not to define a theory with no derivatives: the kinetic term is restored at the
next order, with $Z$ evaluated at the background. So the honest statement is that the limit keeps $V(\rho)$ exactly
and replaces $Z(\rho)$ by a number. The replacement is the truncation, and its error is $O(\partial^{2}/m^{2})$.

**The contrast with the ultralocal candidate.** The internal audit lists a separate candidate, $(\partial\Xi)^{2}/V\to0$,
which would drop the kinetic term altogether and keep the potential's algebra. That is not this limit. The
homogeneous limit keeps the kinetic term; it drops the field-dependence of its normalisation. A reader who conflates
the two will think the phase's dynamics has been thrown away, and it has not: the dynamics is restored at the next
order in $\partial^{2}/m^{2}$.

## Where $0.0570$ Comes From

The number is a coefficient of a logarithm, and its computation is a Hessian at a constant background.

**The reduction.** At constant $\Xi_{0}=(\rho/2)\mathbb{1}$ the functional determinant becomes a finite-dimensional
determinant of the Hessian $M^{2}_{ij}=\partial^{2}V/\partial\chi_{i}\partial\chi_{j}$, and the coefficient of
$\rho^{4}\ln\rho^{2}$ is the trace of the logarithm's $\rho$-dependence.

**Why the gauge and ghost determinants are field-independent.** The background is proportional to the identity, and
the identity commutes with all fifteen generators. So the vector mass matrix at this background is proportional to the
identity in the adjoint, with no $\rho$-dependence, and the ghost determinant likewise. Neither contributes to the
logarithm's coefficient. This is the one place the identity background does real work: at any other background the
gauge sector would contribute, and the coefficient would be different.

**Why the scalar determinant is field-dependent.** The sixteen scalar modes have a Hessian whose eigenvalues depend
on $\rho$, because the quartic terms are evaluated at the background. Diagonalising the Hessian gives the coefficient

$$
V_{1}\supset\frac{9}{16\pi^{2}}\,\lambda_{1}^{2}\,\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}}
=0.0570\,\lambda_{1}^{2}\,\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}},
\qquad \frac{9}{16\pi^{2}}=0.0570 .
$$

**The comparison with the doublet.** A single complex doublet at the same coupling gives $\frac{3\lambda^{2}}{16\pi^{2}}$,
so the matrix's coefficient is three times the doublet's. The factor of three is a count of the matrix's structure,
not a fit, and it is the number the corpus quotes as the phase's one computed quantum number.

| contribution at $\Xi_{0}=(\rho/2)\mathbb{1}$ | depends on $\rho$? | contributes to $\rho^{4}\ln\rho^{2}$? |
|---|---|---|
| sixteen scalar modes | yes | yes: $9\lambda_1^{2}/16\pi^{2}$ |
| fifteen connections | no: identity commutes with all generators | no |
| ghosts | no, for the same reason | no |
| eight Weyl fields | yes, through the Yukawa | separate coefficient, not this one |

The last row is the article's boundary: the fermion determinant does depend on $\rho$, through the mass $y\rho/2$,
and its contribution is computed in the machinery article. The number $0.0570\lambda_1^{2}$ is the scalar Hessian's,
and it is quoted as such.

## Why the Limit Makes the Number Exact

There are two different questions one can ask about an approximation: is the computed number exact *inside* the
limit, and how far is the limit from the case one cares about? The corpus answers the first and not the second.

**Exact inside.** The coefficient is computed at a constant background, with the gauge and ghost determinants
field-independent. Inside the homogeneous limit those are not approximations; they are the definition of the limit. So
the coefficient $0.0570\lambda_1^{2}$ is exact in the limit, in the same sense that the free-particle spectrum is
exact in the free theory: no term of the same order has been dropped.

**Not exact outside.** Away from a constant background, $Z(\rho)$ contributes at the same order in the derivative
expansion, and higher-derivative operators contribute beyond it. The coefficient of $\rho^{4}\ln\rho^{2}$ in the full
effective action is not $0.0570\lambda_1^{2}$; it is that number plus corrections the limit does not compute. The
corrections are $O(\partial^{2}/m^{2})$ and their size is not stated.

**Why the second question is the important one.** A number that is exact inside a limit is only as good as the
limit's distance from the physics. The corpus uses $0.0570\lambda_1^{2}$ as *the* computed quantum number of the
phase, which is a statement about the physics, not only about the limit. So the unstated error is load-bearing, and
this is the one place in the phase where a corner does work it does not price.

## The Number With No Error Bar

The phase's other corners are explicit about their remainders. The loop prints $1.85\%$; the mean field prints $25\%$
and calls it a warning; the cut prints $(E/\Lambda)^2$ and calls it unpaid; the decoupling limit prints a symbol. The
homogeneous limit prints nothing.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| corner | the number it uses | the remainder it states |
|---|---|---|
| classical | $\alpha_4/\pi$ | $1.85\%$ |
| mean-field | $1/N$ | $25\%$, a warning |
| low-energy | $(E/\Lambda)^{2}$ | $3.6\times10^{-28}$ at $\Lambda=M_P$, unpaid |
| strong-coupling | $e^{-2\pi/\alpha_4}$ | none: a bound |
| homogeneous | $0.0570\lambda_1^{2}$ | **not stated** |

This is the article's sharpest sentence. The phase's single computed quantum number is the one number whose
approximation is not priced. The omission is not a contradiction of any corpus claim; it is a gap, and it is the
reason the article exists.

**What would fill it.** A computation of the $O(\partial^{2}/m^{2})$ correction to the coefficient at a physically
relevant background — a gradient, a wall, or a fluctuation — would price the limit. The corpus does not have one, and
the internal audit says so in the article's own words: the error "is nowhere stated".

**What the gap does not license.** It does not license the inference that $0.0570$ is exact in the phase; it licenses
only the inference that $0.0570$ is exact in the limit. The difference between those two sentences is the article's
contribution to the corpus's bookkeeping.

## What Else the Limit Keeps and Drops

The homogeneous limit is not a single decision. It is a rule applied to every term in the effective action, and the
rule is: keep what is a function of $\rho$ at zero derivative, drop what multiplies a derivative.

| object in $\Gamma[\rho]$ | kept? | why |
|---|---|---|
| $V_{\mathrm{eff}}(\rho)$ | yes, to all orders | no derivative |
| $Z(\rho)$ as a number | yes, evaluated at the background | the kinetic term is restored |
| $Z(\rho)$'s field dependence | no | it multiplies $(\partial\rho)^{2}$ |
| $W(\rho)(\partial\rho)^{4}$ | no | higher derivative, and inside the derivative cut |
| the Hessian's eigenvalues at $\rho$ | yes | they are $\rho$-dependent constants |
| the one-loop vacuum energy | yes | a constant, and it shifts $\rho$ |

**What the second and third rows are doing.** They are the whole limit. A reader who reads "homogeneous" as "no
kinetic term" has confused this limit with the ultralocal candidate; a reader who reads it as "no field dependence
anywhere" has confused it with the derivative cut. The limit keeps every constant the background generates and drops
every coefficient that multiplies a gradient of the background, and those are two different sets.

**Why the Hessian counts as kept.** The Hessian is a function of $\rho$, but it is not a derivative of $\rho$: it is a
matrix of second derivatives *with respect to the fields*, evaluated at the point $\rho$. So it is a $\rho$-dependent
number, exactly like $V_{\mathrm{eff}}$, and no limit on derivatives touches it. The operator/field distinction is the
one that matters, and it is easy to lose: $\partial^{2}V/\partial\chi^{2}$ has two derivatives in it, and neither is a
spacetime derivative.

## Why the Identity Background Is Doing the Work

The number $0.0570$ is the scalar Hessian's coefficient and nothing else's, and that is a property of one background.

**The mechanism.** The background $\Xi_{0}=(\rho/2)\mathbb{1}$ is proportional to the identity, and the identity
commutes with every generator of $\mathrm{SU}(4)$. So the vector mass matrix, which is built from the commutators
$[\Xi_{0},T^{a}]$, vanishes identically, and the gauge determinant is $\rho$-independent. The ghost determinant is
built from the same commutators and is also $\rho$-independent.

**What a generic background would do.** Take a background in the Cartan direction, $\Xi_{0}\propto\operatorname{diag}(a,b,c,-a-b-c)$.
Then $[\Xi_{0},T^{a}]\neq0$ for the charged generators, the vector mass matrix has $\rho$-dependent eigenvalues, and the
gauge determinant contributes a term of the same $\rho^{4}\ln\rho^{2}$ form with a coefficient that depends on the
direction. The number would no longer be $9\lambda_{1}^{2}/16\pi^{2}$; it would be that plus a gauge part.

| background | vector mass matrix | gauge contribution to $\rho^{4}\ln\rho^{2}$ | scalar coefficient |
|---|---|---|---|
| $(\rho/2)\mathbb{1}$ | zero | none | $9\lambda_{1}^{2}/16\pi^{2}$ |
| Cartan, generic | $\rho$-dependent | yes | $9\lambda_{1}^{2}/16\pi^{2}$ plus the gauge part |
| traceless, generic | $\rho$-dependent | yes | not $9\lambda_{1}^{2}/16\pi^{2}$: the Hessian splits |

**Why the corpus's background is the one it is.** Because the vacuum is $\Xi=0$ and the symmetric point is the
identity direction; the article computing the potential computes it where the symmetry is largest. That is a
legitimate choice and a simplifying one, and the two properties should not be confused: the background is the
*simplest*, and it is also the one where the count is cleanest. A reader who takes $0.0570$ as "the coefficient of the
phase's one-loop potential" has taken a value at one point of the background space for a property of the space.

**The consequence for the limit's error.** Since the limit is exact at the background where it is applied, the error
it owes is not an error of the background but an error of the *gradient*. That is the next section, and it is where
the two approximations separate: the background choice is exact, the derivative truncation is not.

## The Size of the Error the Limit Owes

The article's claim is that the error is nowhere stated. It is worth saying what shape the error has, because the
shape is derivable even though the coefficient is not.

**The ratio that sets it.** A fluctuation of the background with wavenumber $k$ compares the dropped term
$Z(\rho)(\partial\rho)^{2}\sim Zk^{2}\rho^{2}$ with the kept term $V\sim m^{2}\rho^{2}$. The ratio is $k^{2}/m^{2}$,
and the limit's error on the potential's coefficient is therefore

$$
\left(\frac{k}{m}\right)^{2}=\left(\frac{2\pi\bar\lambda_C}{\lambda}\right)^{2}=(2\pi\varepsilon_{\mathrm{ad}})^{2},
$$

with $\varepsilon_{\mathrm{ad}}=\bar\lambda_C/\lambda$ the adiabatic ratio of the neighbouring article.

**Why the two errors are the same number.** The homogeneous limit's error and the adiabatic corner's error are the same
ratio, because both ask how fast the background varies compared with the only length the field has. That is not a
coincidence of notation; it is the same question asked about two different objects, and the corpus's nine limits
count them separately because they are applied to different quantities.

**What the article can and cannot say about it.** It can say the error is $(2\pi\varepsilon_{\mathrm{ad}})^{2}$ in shape and that it
vanishes with the gradient. It cannot say its size, because neither $\lambda$ nor $m$ is fixed: the relevant
wavelength is set by whatever configuration one applies the potential to, and $m=\mu_\Xi$ has no value. So the error is
a function of two unknowns, and the honest statement is exactly the one the internal audit makes: nowhere stated.

**Why the shape still matters.** Because it tells a reader where the limit is safe. If the configuration of interest
has $\lambda\gg\bar\lambda_C$, the error is small and the limit is a good approximation. If it has
$\lambda\sim\bar\lambda_C$, the error is of order $(2\pi)^{2}$, which is to say the limit has failed. So the limit has
a domain, and the domain is stated by the shape even though the size is not.

## Where the Number Lands

The coefficient $0.0570\lambda_{1}^{2}$ is used in three places in the corpus, and each use inherits the limit's
status.

**The sign flip.** The force-free case's effective theory has a scalar term $+0.0570\lambda_{1}^{2}\rho^{4}\ln\rho^{2}$
and a fermion term $-\tfrac14y^{4}\rho^{4}\ln\rho^{2}/16\pi^{2}$, and the two compete. The flip sits at
$y=2.449\sqrt{\lambda_{1}}$. That number is a ratio of two coefficients, and the ratio is exact inside the limit even
though neither coefficient's absolute size is observable.

**The mass spectrum.** The Hessian's eigenvalues at the background are the tree-level masses shifted by the one-loop
logarithms. The limit keeps them, because they are $\rho$-dependent numbers and not derivatives, so the spectrum at a
constant background is a limit-exact object.

**The vacuum energy.** The one-loop constant term shifts where the potential is minimised. It is kept by the limit for
the same reason and is the least interesting of the three, because a constant can be absorbed into the cosmological
term and the phase does not fix that term anyway.

| use of $0.0570$ | what it needs from the limit | status inside the limit |
|---|---|---|
| the sign flip at $y=2.449\sqrt{\lambda_{1}}$ | the ratio of the two log coefficients | exact |
| the mass spectrum at a constant background | the Hessian's eigenvalues | exact |
| the vacuum energy's shift | the constant term | exact, and unobservable here |

**What the table means for the corpus's confidence.** Every use is a use of a *ratio* or of a *$\rho$-dependent
number at a point*, and the limit is exact for both. So the corpus's reliance on $0.0570$ is not a reliance on an
unpriced approximation; it is a reliance on an exact statement inside a limit whose distance from the physical
configuration is unstated. The distinction is the article's whole point, and it is the distinction between "the number
is right" and "the number applies".

## What This Article Adds

The corpus states the number $0.0570\lambda_1^{2}$ and states, in the internal audit, that the homogeneous limit is
the one it lives in. No article distinguishes that limit from the derivative cut, and the distinction is exact: the
cut keeps $Z(\rho)$ because it is dimension four, and the homogeneous limit drops it because it carries derivatives.
With the distinction in place the number's status becomes clear — exact inside a declared limit, unstated outside it,
and the only computed number in the phase whose approximation is not priced.

## Notation

| symbol | meaning |
|---|---|
| $\rho$ | the magnitude of the identity background, $\Xi_{0}=(\rho/2)\mathbb{1}$ |
| $V(\rho)$ | the tree potential along the identity direction |
| $Z(\rho)$ | the field-dependent kinetic normalisation of $(\partial\rho)^{2}$ |
| $M^{2}_{ij}$ | the Hessian of the potential at the background |
| $\lambda_1$ | the quartic coupling on $\operatorname{tr}\Xi^{4}$ |
| $\partial^{2}/m^{2}$ | the homogeneous limit's small parameter |
| $p/\Lambda$ | the derivative cut's small parameter |

## Further Reading

- [The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components: $0.0570\lambda_1^{2}$](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html). The Hessian, its diagonalisation, and the comparison with the doublet.
- [The Effective Action of the Primordial Model: 1PI, the One-Loop Potential and the Derivative Expansion](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html). The derivative expansion whose $Z(\rho)$ this article drops.
- [The Truncated Action Above $M_{\mathrm{VR}}$: Eleven Rows as a Ceiling, Four Operators Above It, and Three Kinds of Absence](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html). The dimension-four cut this article distinguishes the homogeneous limit from.
- [The Primordial Potential: One Symmetric Minimum Above $M_{\mathrm{VR}}$](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The tree potential kept to all orders.
- [The Machinery Under the Primordial Action: Trace, Curvature, Ghosts and One Loop](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html). The gauge and ghost determinants, and the fermion contribution this coefficient excludes.
- [The Mean-Field Action Above $M_{\mathrm{VR}}$: One Quarter, Two Invariants and the Effective Potential at Large $N$](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html). The other limit that keeps a potential and drops a correction, with its error printed.
