# The Potential the Row Never Entered

----> <a href="../articles_physics_simplified/the-potential-the-row-never-entered_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Corner 7, the trace-mode limit, makes the trace direction heavy and lets the other fifteen fluctuate.
It is the limit that *is* the trace direction, so it is where a term proportional to $t$ has its best chance of being
seen. A corner is a truncation of an object, and when the model changes the object usually changes too, so the corner's
answer usually inherits the change. Does corner 7? What exactly does it evaluate, and how much of the deleted row is
inside what it evaluates?

**The answer.**

$$
\boxed{\;\partial_{t}V_{1}^{\xi}=0,\qquad \partial_{t}V_{\mathrm{tree}}(t=0)=4\lambda_{1}\operatorname{tr}\Xi_{0}^{3}=-96\lambda_{1}v^{3}\ \text{on }D,\qquad\text{neither term contains }y':\ \text{the corner lands on a potential the deletion never entered.}\;}
$$

**The claim.** Corner 7 is not an approximation applied to a changed potential. It freezes the trace direction and
evaluates the potential along it; the tree tilt is a kept quartic's and is the parent's, and the one-loop fermion term
is built from $y\Xi_{0}$ and so contributes no tilt at all. Neither term contains $y'$.
The corner's answer is therefore fixed by the quartic sector and can be audited exactly: no matching, no induced tower,
and no estimate of what the deleted row would have added.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The value is zero, so a *row is deleted* — not a value inside a row,
and not a limit; the trace direction is where that row acted. $D=\operatorname{diag}(-3,1,1,1)$ is a reference direction
in field space and $v$ the scale of the displacement along it; neither is a vacuum expectation value. One loop wherever a
loop is named, and no value is assumed for $\mu_{s}$ or $\lambda_{1}$.

**Position.** The applications shelf of *Biquaternion Universe Primordial Model Traceless-Yukawa*: corner 7's potential,
one of the two limits that leave the origin by a shift. One of the six articles this approximation now carries, and the
companion to [The Spectrum That Does Not Translate](the-spectrum-that-does-not-translate.html), which is what the corner
finds while it is finding this, and to [The Radius That Moves With the Trace](the-radius-that-moves-with-the-trace.html),
which is the same derivative read at corner 6.

## What the Corner Freezes

**The limit.** The parameter is $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})$, and sending it to zero makes the trace direction the
heavy one: one real component at $\mu_{\Xi}+4\mu_{s}$ against fifteen at $\mu_{\Xi}$. The trace mode is then frozen at
its minimum and the fifteen fluctuate around it. It is a Born–Oppenheimer split inside a single row of the density, not
a deletion and not a truncation of the density: every row stays.

**The object.** The corner evaluates the potential on a slice of fixed $\Xi_{0}$, as a function of $t$, with the trace
direction stationary. Its ingredients are the effective potential's $t$-dependent terms, so the question "did the
deletion change the corner?" is the question "does the deleted row appear in any of them?".

## The Tilt Is the Quartic's

**The tilt's row is untouched.** The deletion is row 11, a Yukawa structure. The tilt along the trace direction is made
of the scalar quartics, and the one that supplies it, $\operatorname{tr}\Xi^{4}$ with its $\lambda_{1}$, is the same row
at the same coefficient in both models. So the tilt is a tree number of a row the case kept, and no fermionic datum
enters it.

**The computation.** With $\operatorname{tr}\Xi^{4}\supset 4t\operatorname{tr}\Xi_{0}^{3}$ and $\Xi_{0}=vD$ on the
reference direction,

$$
4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}=4\lambda_{1}t\,v^{3}\operatorname{tr}D^{3}=4\lambda_{1}t\,v^{3}(-24)=-96\lambda_{1}v^{3}t .
$$

The fifth quartic $\lambda_{5}\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ contributes the same $-96\lambda_{5}v^{3}t$,
so with $\lambda_{5}=0$ the coefficient is the trace-direction article's $\partial_{t}V(t=0)=-96(\lambda_{1}+\lambda_{5})v^{3}$,
evaluated at its own zero.

| route to the tilt | expression | on $t\mathbb 1+vD$ |
| --- | --- | --- |
| the quartic's linear term | $4\lambda_{1}t\operatorname{tr}\Xi_{0}^{3}$ | $-96\lambda_{1}v^{3}t$ |
| the derivative at the origin | $\partial_{t}V$ at $t=0$ | $-96(\lambda_{1}+\lambda_{5})v^{3}$ |
| the derivative with $\lambda_{5}=0$ | the same, at the declared zero | $-96\lambda_{1}v^{3}$ |

**What the tilt is made of.** $\lambda_{1}$, $\lambda_{5}$ and $v$. No Yukawa, no fermion mass, no $y'$: the quantity is
a quartic's, and a quartic does not know about the fermion sector at all. This is the first of the corner's two terms,
and it is the parent's exactly, because the rows that produce it are the rows the case kept.

**What it does to the corner.** The tilt is what stops the trace direction from sitting at the origin: with
$\lambda_{5}=0$ the point $t=0$ is stationary only if $\lambda_{1}=0$, so the trace direction's minimum is displaced by
the quartic. That displacement is the corner's answer, and it is fixed by the tree sector with no reference to the
deleted row. The corner leaves the origin and arrives at a potential that the deletion could not have touched, because
the deletion does not act on the rows that make the potential.

## The Loop That Does Not Move

**The fermion loop's argument.** The case's fermion determinant is $\det(iD\!\!\!/\,+y\Xi_{0})$. Its argument carries
$\Xi_{0}$ and nothing else; the trace coordinate $t$ is not in it, because $\Xi_{0}$ is the projector's image and the
projector removes exactly the direction $t$ points along. So the one-loop fermion term,

$$
V_{1}^{\xi}=-\frac{1}{16\pi^{2}}\sum_{i=1}^{4}m_{i}^{4}\Bigl(\ln\frac{m_{i}^{2}}{\mu^{2}}-\frac32\Bigr),
\qquad
m_{i}\in\{-3yv,\,yv,\,yv,\,yv\},
$$

is a function of $v$ and not of $t$, and on the frozen trace direction it contributes a constant:

$$
\partial_{t}V_{1}^{\xi}=0 .
$$

**What a constant does to a tilt.** Nothing. It shifts the level of the potential along the frozen direction and leaves
every derivative in $t$ alone: no tilt, no curvature, no displacement. Where the trace direction sits and how stiff it is
are unaffected by the fermion loop at this order: the graph of $V$ against $t$ is the tree and scalar-loop graph raised
or lowered by a $v$-dependent constant.

**The parent's version, for contrast.** In the parent the argument is $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$, whose
eigenvalues $y(t-3v)+4y't$ and $y(t+v)+4y't$ do depend on $t$, so the parent's fermion loop tilts the trace direction.
That is one more face of $\partial_{t}\mathbb M=(y+4y')\mathbb 1$, stated once in each of the three articles; here its
consequence is narrow — in the case the loop is not merely small in its $t$-dependence, it has none.

| term of $V$ on the frozen direction | built from | holds a fermion mass? | could it carry $y'$? |
| --- | --- | --- | --- |
| the quartic tilt | the scalar quartics, kept rows | no | no: a quartic holds no Yukawa |
| the scalar loop $V_{1}^{\Xi}$ | the Hessian of the quartics | no | no: the Hessian holds no Yukawa |
| the gauge loop $V_{1}^{A}$ | $\operatorname{tr}\Xi^{2}$ and $g_{4}$ | no | no: no fermion in the object |
| the fermion loop $V_{1}^{\xi}$ | $\det(iD\!\!\!/\,+y\Xi_{0})$ | yes | no: the argument is $\Xi_{0}$, which has no $t$ |

Only the last row can hold a fermion mass, and its argument is the one object in the list that carries no trace: that is
the whole reason the deletion has nothing to act on here.

**The guard.** This is a one-loop statement about the tilt, not a claim that $y'$ appears at a higher order in the loop.
The loop's $t$-independence is in fact exact at every order, because the determinant's argument never contains $t$; that
stronger statement is [Independent at Every Order](independent-at-every-order.html)'s subject. Here the content is
narrower: a quartic cannot carry a Yukawa coupling, so the tilt cannot hold the deleted row.

## Why the Object Can Be Audited Exactly

**The criterion.** An approximation can be audited exactly when its object is fixed by the rows the model kept, so that
checking the answer needs no knowledge of the rows it does not have. Corner 7 meets the criterion twice: the tilt is a
quartic's, and the loop's $t$-behaviour is the absence of $t$ from the determinant's argument.

**What that buys.** Three things a changed object would not give. No matching: the corner does not have to compute what
the deleted row would have contributed and subtract it, because the row contributes nothing to this object. No tower:
the endpoint is the same potential the density has, with the trace direction frozen, not a potential plus induced
operators. No error bar of the deletion's: there is no term of order $y'$ to neglect, so the accuracy is set entirely by
the corner's own parameter and the loop order, both of which it states.

**The contrast that makes the point.** Corner 6's object is the mass matrix, and the deletion is a term in it: the
radius moves, and the corner owes that movement. Corner 8's object is the pressure, and the deletion is an absent term:
the corner owes an absence. Corner 7's object is the potential's $t$-dependence, and the deletion is not in it: the
corner owes nothing, and its tilt is the parent's, being a row the case kept. The three corners that leave the
origin divide by what the deletion does to their objects — moved, absent, and untouched — and this is the untouched one.
So the answer to "how much of the trace-direction dynamics comes from the trace-Yukawa?" is "none of the tilt and none
of the one-loop curvature", and it is an identity rather than an estimate.

## What the Corner Finds Instead

**The rigidity.** The corner does find something the parent does not have, and it is not in the potential: it is in the
spectrum. On $t\mathbb 1+vD$ the parent's four masses translate together as $t$ varies and the case's are pinned. The
corner's own object cannot see this, because it is a statement about the potential's dependence on $t$ and the rigidity is
a statement about the masses'; but the corner is where the two are read side by side. That is [The Spectrum That Does Not
Translate](the-spectrum-that-does-not-translate.html)'s subject, and it is not re-derived here.

**The division of labour.** Corner 7's answer splits cleanly: in the potential the quartic's tilt and a fermionic
constant, exact and $y'$-free; in the spectrum a rigidity, exact, $y'$-dependent in its cause and unprinted. The first
is why the corner can be trusted; the second is why the deletion is not invisible.

**The honest summary.** The corner freezes one direction, and along it the case's potential is built from rows both
models keep. The one term that could have differed, the fermion loop, differs by being independent of the coordinate. So
this is not an approximation that happens to be accurate on a changed object; its object the change never reached.

## What This Article Adds

The internal note records corner 7 as "reached, decisively" and says the corner stops at a potential the deletion never
entered. This article makes the auditability criterion explicit: an object is auditable exactly when it is fixed by the
kept rows, and corner 7's is, twice — the tilt is a quartic's and the determinant's argument has no trace. It lists the
corner's four ingredients and shows that none can carry $y'$, which is stronger than "the terms computed happen to be
$y'$-free".

The second addition is the contrast of the three corners that leave the origin. Corner 6's object is moved by the
deletion, corner 8's loses a term to it, and corner 7's is untouched. That triad is the precise sense in which the
note's phrase "where the deletion is not a perturbation" is a statement about objects and not about sizes.

The third is the separation of what the corner finds. The potential's answer is exact and $y'$-free; the spectrum's is
exact and depends on $y'$ through the derivative. Keeping them apart is what lets the corner be audited and the deletion
be visible at the same time, without either claim borrowing strength from the other.

## Notation

| symbol | meaning |
| --- | --- |
| $y$, $y'$ | the traceless Yukawa coupling, and the deleted trace one |
| $\Xi_{0}$, $t$ | the traceless part, and $t=\tfrac14\operatorname{tr}\Xi$ |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, a direction in field space, not a vacuum expectation value |
| $V_{1}^{\xi}$, $V_{1}^{\Xi}$, $V_{1}^{A}$ | the fermion, scalar and gauge one-loop terms |
| $\lambda_{1}$, $\lambda_{5}$ | the quartics $\operatorname{tr}\Xi^{4}$ and $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ |
| $\mu_{\Xi}$, $\mu_{s}$ | the two scalar mass parameters, fifteen and one |

## Further Reading

- [The Spectrum That Does Not Translate](the-spectrum-that-does-not-translate.html). What the corner finds while it finds this: the rigidity of the four masses.
- [The Radius That Moves With the Trace](the-radius-that-moves-with-the-trace.html). The same derivative at corner 6, where the object is moved and the corner owes the movement.
- [The Effective Theory of the Traceless-Yukawa Case](the-effective-theory-of-the-traceless-yukawa-case.html). $V_{1}^{\xi}$, the $81:3$ split, $\partial_{t}V_{1}^{\xi}=0$ and the fork left open.
- [The Trace Direction of the Condensate Above $M_{\mathrm{VR}}$](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html). The tilt $-96(\lambda_{1}+\lambda_{5})v^{3}$ and the plane it lives on.
- [The Chain of the Traceless-Yukawa Case](the-chain-of-the-traceless-yukawa-case.html). Why the determinant's argument is $\Xi_{0}$, and the second derivative that gives the trace mass no fermionic correction at one loop.
- [Not a Correction, a Term](not-a-correction-a-term.html). The three corners that leave the origin, by what the deletion does to their objects.
