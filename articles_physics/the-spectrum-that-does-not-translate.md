# The Spectrum That Does Not Translate

----> <a href="../articles_physics_simplified/the-spectrum-that-does-not-translate_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** On $\Xi=t\mathbb 1+vD$ the case has four Dirac masses and the parent has four, and the category prints
number after number built from them: a heavy-to-light ratio, a splitting, the invariants $\operatorname{tr}\mathbb M^{2}$
and $\operatorname{tr}\mathbb M^{4}$, a determinant. The two spectra are visibly different expressions. Which of the
printed numbers can see the difference, and if none can, where is the difference?

**The answer.**

$$
\boxed{\;m_{H}-m_{L}=4yv\ \text{in every reading of the Yukawa block},\qquad \partial_{t}\mathbb M=(y+4y')\mathbb 1\ \text{in the parent and }0\ \text{in the case}:\ \text{the deletion does not change the spacing, it removes the spectrum's dependence on the trace.}\;}
$$

**The claim.** The deletion does not change the spacing of the spectrum. The splitting is $4yv$ in the parent, in the
action with the row deleted and nothing else done, and in the case, because it is a difference and every change either
model makes to the masses is a common shift. What the deletion removes is the common part: in the parent all four masses
translate together as $t$ varies, and in the case they do not move at all. The case's entries are therefore the parent's
entries at $t=0$, carried unchanged along the whole trace line, and the difference between the models is a derivative with
respect to $t$ and never a spacing.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The value is zero, so a *row is deleted* — not a value inside a row,
and not a limit; the trace direction is where that row acted. $D=\operatorname{diag}(-3,1,1,1)$ is a reference direction
in field space and $v$ the scale of the displacement along it; neither is a vacuum expectation value, and no mass is
computed in the phase. The spectrum is the tree mass matrix's; the one-loop fork about which operator the fermion loop
uses is not decided here.

**Position.** The applications shelf of *Biquaternion Universe Primordial Model Traceless-Yukawa*: corner 7's rigidity,
one of the two limits that leave the origin by a shift. One of the six articles this approximation now carries, and the
companion to [The Radius That Moves With the Trace](the-radius-that-moves-with-the-trace.html), which reads the same
derivative as the movement of a threshold, and to [The Potential the Row Never Entered](the-potential-the-row-never-entered.html),
which reads the trace-direction potential the corner lands on.

## Two Parts of a Mass

**The decomposition.** Every entry of the mass matrix on the trace line splits into a part that depends on $v$ and a part
that depends on the trace:

$$
m(t)=m(0)+\bigl(\partial_{t}m\bigr)\,t .
$$

A difference of two entries is therefore independent of the second part, whatever it is, and a statement about the shape
of the spectrum — a gap, a spacing, a ratio at fixed $t$ — cannot see a common shift. The whole bookkeeping of the
deletion at the level of the spectrum reduces to one question: is the second part zero?

**The three columns.** The case differs from the parent's Yukawa block in two ways, and it pays to separate them. The
row is deleted, which removes one structure; and the surviving row is written with the projector, $y\bar\xi\Xi_{0}\xi$,
which is not the parent's $y\bar\xi\Xi\xi$. The middle column below is the first change alone, and it is not a model of
the corpus; it is there to show which change does what.

| object | the parent | the row deleted alone | the case |
| --- | --- | --- | --- |
| the mass matrix | $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ | $y\Xi$ | $y\Xi_{0}$ |
| the heavy entry | $y(t-3v)+4y't$ | $y(t-3v)$ | $-3yv$ |
| the light entry, three times | $y(t+v)+4y't$ | $y(t+v)$ | $yv$ |
| the heavy minus the light | $4yv$ | $4yv$ | $4yv$ |
| $\partial_{t}\mathbb M$ | $(y+4y')\mathbb 1$ | $y\mathbb 1$ | $0$ |
| at $t=0$ | $-3yv$ and $yv$ | $-3yv$ and $yv$ | $-3yv$ and $yv$ |

**What the middle column shows.** Deleting the row removes $4y't$ from every entry and leaves $y(t-3v)$ and $y(t+v)$:
the masses still translate, now at the rate $y$. The projector removes one more piece, the $yt$ that $\Xi$ carries and
$\Xi_{0}$ does not. Only after both does the entry become $-3yv$, a number with no $t$ in it. So the case's rigidity is
the deletion's and the projector's together; attributing it to the deletion alone assigns half of it to the wrong act.

**Why the splitting survives both.** A common shift cannot change a difference, and both changes are common: $4y't$ is
proportional to $\mathbb 1$, and so is the projector's $-yt$. The splitting is therefore $4yv$ in all three columns at
every $t$; the spacing is a property of $\operatorname{tr}D=0$, not of the Yukawa block's size.

## Why No Printed Number Records It

**The books, classified by what they are.** The category's printed numbers that come from the spectrum are of two kinds,
and the difference matters because only one of them is insensitive at every $t$.

| printed number | what it is | would a common shift move it? |
| --- | --- | --- |
| $m_{H}-m_{L}=4yv$ | a difference of two entries | no: invariant at every $t$ |
| $\operatorname{tr}\mathbb M^{2}=12y^{2}v^{2}$ | a symmetric function, read at $t=0$ | yes, and it is read at the origin |
| $\operatorname{tr}\mathbb M^{4}=84y^{4}v^{4}$ | a symmetric function, read at $t=0$ | yes, and it is read at the origin |
| $\det\mathbb M=-3y^{4}v^{4}$ | a product, read at $t=0$ | yes, and it is read at the origin |
| $81:3$ and $-126$ | the logarithms' weights, from the eigenvalues at $t=0$ | yes, and they are read at the origin |
| the ratio $m_{H}/m_{L}=-3$ | a ratio, read at $t=0$ | not at the origin; it moves with $t$ in the parent |

**Two kinds of blindness, and the difference.** A difference is blind to a common shift at every field point: it is
insensitive to the deletion for a structural reason that no choice of field point can spoil. A symmetric function is not
blind to a shift at all; it is saved only because the category reads it at the origin, where the shift is zero. The
table's second group is therefore origin-read, not shift-invariant, and a reader who writes "$84y^{4}v^{4}$ is
$t$-independent" has said something true about the number and false about the reason. It is the value at $t=0$; the
function it came from moves.

**What the classification settles.** Every printed number is either a difference, which cannot record a common shift, or
an origin-read value, taken where the shift vanishes. So no printed number can record the difference between the two
spectra, and it must be looked for where the books do not go: in the derivative with respect to $t$.

## The Invariants Off the Origin

**The decomposition that makes the computation one line.** On the line the parent's mass matrix is a scalar multiple of
the identity plus a traceless piece that does not move:

$$
\mathbb M_{\mathrm{parent}}=y\Xi_{0}+(y+4y')\,t\,\mathbb 1,
\qquad
\operatorname{tr}\Xi_{0}=0,\quad \operatorname{tr}\Xi_{0}^{3}=-24v^{3},\quad \operatorname{tr}\Xi_{0}^{4}=84v^{4},
$$

with the traces read off $D=\operatorname{diag}(-3,1,1,1)$. Every trace of $\mathbb M$ is then a binomial expansion in
$(y+4y')t$, and every coefficient is a trace of $y\Xi_{0}$.

**The three invariants, exactly.** Term by term,

$$
\begin{aligned}
\operatorname{tr}\mathbb M^{2}&=12y^{2}v^{2}+4(y+4y')^{2}t^{2},\\
\operatorname{tr}\mathbb M^{4}&=84y^{4}v^{4}-96y^{3}v^{3}(y+4y')\,t+72y^{2}v^{2}(y+4y')^{2}t^{2}+4(y+4y')^{4}t^{4},\\
\det\mathbb M&=\bigl(-3yv+(y+4y')t\bigr)\bigl(yv+(y+4y')t\bigr)^{3}.
\end{aligned}
$$

The odd terms are not all absent: $\operatorname{tr}\mathbb M^{2}$ loses its linear term because
$\operatorname{tr}\Xi_{0}=0$, while $\operatorname{tr}\mathbb M^{4}$ keeps one because $\operatorname{tr}\Xi_{0}^{3}=-24v^{3}$
does not vanish. That asymmetry is the reason the two invariants behave differently under the shift.

| printed number | the case's value, at every $t$ | the parent's value at $t=0$ | the parent's exact function of $t$ |
| --- | --- | --- | --- |
| $\operatorname{tr}\mathbb M^{2}$ | $12y^{2}v^{2}$ | $12y^{2}v^{2}$ | $+\,4(y+4y')^{2}t^{2}$ |
| $\operatorname{tr}\mathbb M^{4}$ | $84y^{4}v^{4}$ | $84y^{4}v^{4}$ | $-96y^{3}v^{3}(y+4y')t+\dots$ |
| $\det\mathbb M$ | $-3y^{4}v^{4}$ | $-3y^{4}v^{4}$ | $\bigl(-3yv+ct\bigr)\bigl(yv+ct\bigr)^{3}$, $c\equiv y+4y'$ |
| $81:3$ | $3^{4}$ against $3\cdot1^{4}$ | the same | the weights of the four eigenvalues, which move |

**What the corrections are at leading order.** The first thing the shift does to a symmetric function is quadratic in
$\operatorname{tr}\mathbb M^{2}$ and linear in $\operatorname{tr}\mathbb M^{4}$, and both coefficients are computable
from $D$ alone: $4$ and $-96y^{3}v^{3}$. So "the invariants are read at the origin" is a statement with a precise price —
the neglected piece of $\operatorname{tr}\mathbb M^{2}$ is $4(y+4y')^{2}t^{2}$, and it is positive, so the parent's
invariant grows away from the origin while the case's is flat.

**The $-96$, and why it is not a bridge.** The linear coefficient of $\operatorname{tr}\mathbb M^{4}$ is
$-96y^{3}v^{3}(y+4y')$, and the trace-direction article's tree tilt is $-96\lambda_{1}v^{3}t$. The factor is the same
because both are $4$ times $\operatorname{tr}D^{3}=-24$: one from expanding $(y\Xi_{0}+ct\mathbb 1)^{4}$, the other from
$4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}$. It is exact and it is misleading, and the internal note says so: no relation
between $\lambda_{1}$ and $y$ is implied, and a reader who reads the coincidence as a bridge between the fermion and
scalar sectors has read a factor of $-24$ twice.

**What the invariants do not do.** They do not become shift-invariant at any $t$: the shift is not a symmetry of these
functions, only a translation of the point at which they are sampled. A function of one variable cannot be invariant
under a translation of that variable unless it is constant, and the parent's are not. That is why the classification has
two entries and not one, and why the case's invariants are constant for a reason the parent's never are.

## The Rescaled Coordinate

**The parent's spectrum as a function of a rescaled coordinate.** Write

$$
u\equiv\Bigl(1+\frac{4y'}{y}\Bigr)t ,
$$

so that the parent's heavy entry is $y(u-3v)$ and its light entry is $y(u+v)$. The parent's spectrum is then the case's
family of spectra, evaluated at $u$ instead of at $t$: one heavy line and three light ones, the same coefficients, and
the trace coordinate rescaled by the factor the row supplies. The case is the point $u=0$, held there for every $t$.

**The ratio, exactly.** With $m_{H}=y(u-3v)$ and $m_{L}=y(u+v)$,

$$
\frac{m_{H}}{m_{L}}=\frac{u-3v}{u+v}=\kappa\Bigl(\frac{u}{v}\Bigr),
$$

where $\kappa$ is the trace-direction article's condensate ratio, $\kappa(\tau)=(\tau-3)/(\tau+1)$. The page's $\kappa$
and the spectrum's ratio are the same function, and the row's effect is to replace the condensate's $\tau$ by
$\tau_{u}=(1+4y'/y)\tau$. The case sits at $\tau_{u}=0$, where $\kappa=-3$, at every point of the line. This is not the
statement that the ratio is a free input: $\tau_{u}$ is fixed by $t$ and by $y'/y$, and the point is that the deformation
acts on the spectrum as a change of the coordinate the ratio is read at, not as a change of the ratio's functional form.

**What this does not say.** The two ratios are not equal at $t\neq0$: the parent's moves and the case's is $-3$
everywhere. The difference is a rescaling of the coordinate the ratio is read at and not a reshaping of the spectrum,
which is the precise content of "the case is rigid where the parent is displaceable".

## What One Point Fixes

**The measurement.** A spectrum measured at one field point gives four masses and therefore two distinct numbers: the
heavy entry once and the light entry three times. Everything a single-point measurement can know is a function of those
two, and it is worth naming what they are.

**The two combinations.** They are the mean and the spread:

$$
\overline{m}\equiv\frac{\operatorname{tr}\mathbb M}{4}=\frac{m_{H}+3m_{L}}{4},
\qquad
m_{L}-m_{H}=4yv .
$$

The spread is the splitting, and it is $4yv$ in both models. The mean is the mass matrix's own trace coordinate, and
there the models part: $\operatorname{tr}\mathbb M_{\mathrm{case}}=0$ because $y\Xi_{0}$ is traceless, while
$\operatorname{tr}\mathbb M_{\mathrm{parent}}=4(y+4y')t=4yt+16y't$ is the sum of the surviving row's trace piece and the
deleted row's.

| what is measured | the combination | the case | the parent |
| --- | --- | --- | --- |
| the spread of the four masses | $m_{L}-m_{H}$ | $4yv$ | $4yv$ |
| the mean of the four masses | $\operatorname{tr}\mathbb M/4$ | $0$ | $(y+4y')t$ |
| the ratio | $m_{H}/m_{L}$ | $-3$ | $\kappa\bigl((1+4y'/y)t/v\bigr)$ |

**What one point cannot separate.** Grant the measurement and ask what it fixes about the model. The spread fixes $yv$;
the mean fixes $(y+4y')t$, which is one combination of $y'$ and $t$ and not two. So a single spectrum cannot tell a model
with a trace-Yukawa and a displaced field point from one with a different trace-Yukawa at the origin: only the product
$(y+4y')t$ is measured. Separating them requires a second field point — that is, a derivative — and the derivative is
exactly what the case's spectrum does not have.

**The orbit picture, and what it is worth.** At fixed $v$ the parent's spectra form a one-parameter family, the orbit of
the common shift, and a single-point measurement locates a point on that orbit without determining the orbit's parameter
separately from the coordinate. The case's family is a point: its mean is zero at every $t$, so there is no orbit to be
on. That is the same statement as the rigidity, read as a statement about what a fit can extract rather than about what
$t$ does.

## Where the Difference Lives

**The derivative.** Differentiate the mass matrix in the trace coordinate at fixed $v$:

$$
\partial_{t}\mathbb M_{\mathrm{parent}}=4y'\mathbb 1+y\mathbb 1=(y+4y')\mathbb 1,
\qquad
\partial_{t}\mathbb M_{\mathrm{case}}=0 .
$$

The first term is the deleted row's; the second is the surviving row's trace piece, which the projector removes. The
spectrum's dependence on the trace is exactly the part of the mass matrix that the case does not have, and the article's
whole content is that this is a derivative and not a difference.

**Why the books cannot see it.** A derivative in $t$ is not a function of the spectrum at a point; it is a statement
about a family. Every printed number of the category is a value at one point, and every difference among values is
invariant under the shift the derivative generates. To record the difference one would need a printed number that is a
derivative in $t$ of a fermion quantity, and the category prints none.

**The two guards.** The corner is not destroyed, and the spacing does not move. The first holds at every $t$ in the
case and at all but one in the parent, where the heavy mass vanishes and there is no state left to integrate out. The
second holds because a common shift cannot change a difference, and $4y't$ and $-yt$ are both common. Together the two
guards locate the difference exactly, in $\partial_{t}\mathbb M$, and leave nothing else for it to be.

**The same derivative, stated once.** $\partial_{t}\mathbb M=4y'\mathbb 1$ is also the derivative that moves corner 6's
radius in the companion article. There it is read as a threshold that drifts; here as a spectrum that translates. One
object with two consequences: the two articles each state the identity once, and neither derives more from it than it
says, since a common shift moves positions and never spacings.

**What the rigidity is not.** It is not a symmetry of the model. The trace direction is a direction in field space like
any other, and the scalar potential distinguishes its points: the quartic's cubic term is
$4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}=-96\lambda_{1}v^{3}t$, non-zero for $\lambda_{1}\neq0$, so the potential
has a slope along the line and the field knows where on it is. What is insensitive to $t$ is the fermion mass matrix alone. So
the correct statement is "the spectrum is rigid", not "the case has a shift symmetry": a symmetry would have to act on
$\Xi$ and leave the whole action fixed, and the action's potential is not fixed. The distinction matters because a reader
who upgrades the rigidity to a symmetry will predict a Goldstone that the model does not have.

## What This Article Adds

The internal note says the case is rigid along the trace direction where the parent is displaceable, and the companion
article states the two columns of masses. This article separates the two acts that produce the rigidity — the deletion of
the row and the projector on the surviving one — and shows that the middle column, the deletion alone, is still
displaceable. That is the correction a reader needs: the case's rigidity is not the deletion's effect alone, and the
number $y$ that survives in the deleted-only column is not a small correction to anything.

The second addition is the classification of the printed numbers. A difference is shift-invariant; a symmetric function
is only origin-read. The two reasons are different, and the category's bookkeeping conflates them when it writes that the
invariants do not move because they are read at the origin — true — and leaves the impression that the difference's
absence from the books is a consequence of where the numbers are read. It is not: no origin-read number and no difference
could record it, and that is why the spectrum's rigidity is invisible to the books by construction.

The third is the rescaling. The row acts on the spectrum as $t\mapsto(1+4y'/y)t$, so the parent's ratio is the plane's
$\kappa$ at a rescaled coordinate and the case's is $\kappa(0)=-3$. The statement is exact, it uses the same $\kappa$ as
the trace-direction article, and it makes the guard sharp: a rescaling cannot change a difference, and it can and does
change a ratio.

The fourth is the invariants. Writing $\mathbb M=y\Xi_{0}+ct\mathbb 1$ with $c=y+4y'$ gives
$\operatorname{tr}\mathbb M^{2}=12y^{2}v^{2}+4c^{2}t^{2}$ and
$\operatorname{tr}\mathbb M^{4}=84y^{4}v^{4}-96y^{3}v^{3}ct+72y^{2}v^{2}c^{2}t^{2}+4c^{4}t^{4}$, so the printed
numbers are the $t=0$ slices of explicit functions, and the price of reading them at the origin is a coefficient, not an
unknown. The linear coefficient's $-96$ is the tree tilt's $-96$ for the trivial reason that both are $4\operatorname{tr}D^{3}$,
and the article says so rather than letting the coincidence suggest a relation between $\lambda_{1}$ and $y$.

The fifth is the tracelessness. The case's mass matrix has zero trace, so its four masses have zero mean and the parent's
have mean $(y+4y')t$; a single-point spectrum measures the mean and the spread, and the parent's mean is the one
combination of $y'$ and $t$ that the data fix. That is what makes the rigidity a statement about measurement and not
only about fields: separating $y'$ from $t$ needs a derivative in the field, and the case's spectrum has none to give.

## Notation

| symbol | meaning |
| --- | --- |
| $y$, $y'$ | the traceless Yukawa coupling, and the deleted trace one |
| $\Xi_{0}$, $t$, $\tau$ | the traceless part, $t=\tfrac14\operatorname{tr}\Xi$, and $\tau=t/v$ |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, a direction in field space, not a vacuum expectation value |
| $\mathbb M$ | the fermion mass matrix, $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ in the parent and $y\Xi_{0}$ in the case |
| $m_{H}$, $m_{L}$ | the heavy entry and the light entry, once and three times |
| $u$ | $(1+4y'/y)t$, the rescaled trace coordinate |
| $\kappa$ | $\ell/q$ on the condensate's plane, equivalently $(u-3v)/(u+v)$ for the spectrum |

## Further Reading

- [The Radius That Moves With the Trace](the-radius-that-moves-with-the-trace.html). The same derivative read as the radius of corner 6.
- [The Potential the Row Never Entered](the-potential-the-row-never-entered.html). What corner 7 finds in the potential while it is finding this rigidity.
- [The Traceless Yukawa: The Mass Matrix, the Factor Three and the Trace That Does Not Enter](the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter.html). The case's mass matrix and the fork over which operator the loop uses.
- [The Deleted Row Is Invisible Where the Numbers Are Taken](the-deleted-row-is-invisible-where-the-numbers-are-taken.html). The same spectrum in two columns, and the printed numbers.
- [The Trace Direction of the Condensate Above $M_{\mathrm{VR}}$](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html). $\kappa$, $\tau$ and the Möbius map this article reuses.
- [The Chain of the Traceless-Yukawa Case](the-chain-of-the-traceless-yukawa-case.html). Why the fermion determinant depends on $\Xi_{0}$ and not on the trace.
