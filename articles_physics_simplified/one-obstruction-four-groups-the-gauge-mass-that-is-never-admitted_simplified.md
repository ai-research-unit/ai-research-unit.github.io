# __One Obstruction, Four Groups: The Gauge Mass That Is Never Admitted (simplified)__

----> <a href="../articles_physics/one-obstruction-four-groups-the-gauge-mass-that-is-never-admitted.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A connection transforms inhomogeneously, $A_{\imath}\mapsto\tilde gA_{\imath}\tilde g^{-1}+\tilde g\,\partial_{\imath}\tilde g^{-1}$, so a mass term $m^{2}\sum_{\imath}A_{\imath}A_{\imath}$ — quadratic, with no derivative, hence a tensor built from a connection — cannot be invariant in any group: the same computation forbids the gluon's mass, the photon's, the $W$'s and $Z$'s before breaking, and the fifteen generators' of $\mathrm{SU}(4)$, differing only in the index range.

## The Load-Bearing Ideas

### 1. The argument, once

The second term of the transformation is the whole difference between a connection and a tensor, and it is why a coordinate cannot be a vector: expanding the transformed mass term, the conjugation part gives back $m^{2}\sum A_{\imath}A_{\imath}$ by cyclicity, the derivative part gives a positive-definite contribution, and the cross term, linear in $\partial\tilde g^{-1}$, is nonzero whenever $\tilde g$ varies. The failure is not a cancellation gone wrong but the absence of a partner: there is no second term in a mass term that could cancel the cross term.

Infinitesimally, with $\tilde g=e^{\alpha^{a}\tau_{a}}$ and $\tau_{a}$ anti-Hermitian, $\delta A_{\imath}=[A_{\imath},\alpha]+\partial_{\imath}\alpha$, so

$$
\delta\Bigl(m^{2}\sum_{\imath}A_{\imath}A_{\imath}\Bigr)=2m^{2}\sum_{\imath}A_{\imath}\bigl([A_{\imath},\alpha]+\partial_{\imath}\alpha\bigr),
$$

which vanishes for every $\alpha$ only if $m=0$ — this is the invariance filter applied to one candidate, with the same answer in every group. The obstruction is not the mass but the inhomogeneous term of the transformation; were $A$ a tensor, the mass term would be admitted, and that is Proca.

### 2. The four cases, one computation

| group | index range | what fails |
|---|---|---|
| $\mathrm{U}(1)$ | $1$ | the derivative term alone: $\delta A_{\imath}=\partial_{\imath}\lambda$, so the variation $2m^{2}A_{\imath}\partial_{\imath}\lambda$ is a total derivative only for constant $\partial_{\imath}\lambda$, that is never for a local $\lambda$ |
| $\mathrm{SU}(2)$ | $3$ | both pieces: $[A_{\imath},\alpha]$ is generically nonzero, so even a constant $\alpha$ fails |
| $\mathrm{SU}(3)$ | $8$ | both pieces, with the eight Gell-Mann generators |
| $\mathrm{SU}(4)$ | $15$ | both pieces, with the fifteen generators and sixteen arrays |

The abelian case is the weakest form — no commutator, and the obstruction survives on the derivative term alone — and the non-abelian cases fail on the commutator as well. What changes across the four is only the index range $1$, $3$, $8$, $15$; what does not change is the inhomogeneous term, the cross term it produces, and the verdict; the group's dimension never enters. The corpus's sentences are four statements of this: the photon's mass is forbidden by the abelian case; the electroweak vector masses must come from a scalar's expectation, because the mass term is not admitted and the only route to a massive vector is an admitted term that produces an effective mass (the scalar's kinetic term with $\langle\Xi\rangle\ne0$), which is why "spontaneous symmetry breaking" is not decoration; "a mass term $m^{2}\sum_{a}\sum_{\imath}G_{a,\imath}G_{a,\imath}$ is not admitted, because it is not invariant; the gluon is therefore massless by what the action permits and not because its mass happens to be small" — note that this does not say the mass is unobserved, only that the action has no place to put one; and "no mass for the fifteen", with the masses coming from $\langle\Xi\rangle$ and being the restructuring's. A reader who takes the four sector sentences as four discoveries looks for a common cause and finds, correctly, that the group is not it — the invariance requirement is.

### 3. The contrast that makes it sharp: Proca

A Proca field carries the same carrier and admits the mass term, because it is not a connection: it transforms as a tensor, with no inhomogeneous term, so

$$
\mathcal{L}_{\mathrm{Proca}}=-\tfrac14\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}+\tfrac12m^{2}\sum_{\imath}A_{\imath}A_{\imath}
$$

has both terms admitted — same symbol, same carrier, same dimension, opposite verdict, because the transformation law differs. The mass term there also does two jobs: varying it produces $m^{2}\partial_{\imath}A_{\imath}=0$ as part of the field equation, so the Lorenz condition is a consequence of the action and not an extra constraint, whereas in the gauge theory that role is played by a gauge choice imposed by hand because no admitted term imposes it. The Proca action is the anti-gauge action: its mass is precisely the candidate the gauge filter rejects, which is why a massive vector and a gauge field cannot be the same object and why the electroweak vector masses require breaking.

### 4. The exclusion is group-blind; the survivor set is not

The invariant polynomials of the adjoint are generated by $\operatorname{tr}F^{k}$ for $k=2,\dots,N$ ($N$ the size of the defining representation): $\mathrm{SU}(2)$ has no cubic, $d_{abc}\equiv0$, so $\operatorname{tr}F^{3}\equiv0$ identically; $\mathrm{SU}(3)$ has a nonzero cubic generated by $d_{abc}$; $\mathrm{SU}(4)$ has the cubic and a quartic — so the number of admissible terms at a given dimension is a function of the group, and the function is the rank. At dimension four this does not bite: $\operatorname{tr}F^{3}$ has dimension six and the Pauli term dimension five, so the four groups' dimension-four lists coincide, and the corpus's one action per force is a fact about dimension four and not about groups. At dimension six the term is admitted by $\mathrm{SU}(3)$ and $\mathrm{SU}(4)$ and forbidden by $\mathrm{SU}(2)$, with the carrier, the transformation law and the dimension all unchanged — a verdict that is the group's and no other filter's. Two further facts are the group's: the reality type of the fundamental — $\mathrm{SU}(2)$'s is pseudo-real, so a single doublet admits a Majorana mass, while $\mathrm{SU}(3)$'s is complex, so a triplet alone does not and the term needs a triplet–antitriplet pair — and the Casimir, which fixes the normalisation the group assigns to a term it admits, so the same $\operatorname{tr}F^{2}$ carries a different coefficient at each force, and that coefficient is the group's index and not a convention. So the gauge-mass obstruction is group-blind, which is why four sectors state it identically, and the survivor set is group-specific, which is why their actions are not one action with a different index range.

## What the Article Does Not Claim

- It does not claim every group forbids every mass: a group acting on a tensor forbids nothing, and a *global* symmetry forbids nothing either — the whole argument is the locality of the transformation; a mass term is forbidden by a local symmetry, not by a symmetry.
- It does not claim the obstruction is dynamical: nothing says a massive gluon is unstable or inconsistent, only that the density cannot contain the term; whether the resulting theory is healthy is a separate question.
- It does not explain the masses that do occur — the $W$'s, the $Z$'s and the fifteen's come from a scalar's expectation, a different mechanism in a different article; this article explains the absence and only the absence.
- It does not claim the group decides nothing, since the survivor set outside the mass term is group-specific.

## Five-Sentence Summary

1. A connection's transformation carries an inhomogeneous derivative term, so a derivative-free quadratic mass term produces a cross term with no partner to cancel it.
2. Infinitesimally the variation is $2m^{2}\sum_{\imath}A_{\imath}([A_{\imath},\alpha]+\partial_{\imath}\alpha)$, which vanishes for every generator only at $m=0$.
3. The same computation covers $\mathrm{U}(1)$, $\mathrm{SU}(2)$, $\mathrm{SU}(3)$ and $\mathrm{SU}(4)$, differing only in the index range $1$, $3$, $8$, $15$, with the abelian case the weakest form and the obstruction surviving on the derivative term alone.
4. The Proca field, being a tensor, admits the same mass term, and there the mass imposes the Lorenz condition instead of needing a gauge choice imposed by hand — the anti-gauge action.
5. What the group decides is everything else: the cubic $\operatorname{tr}F^{3}$ exists for $\mathrm{SU}(3)$ and $\mathrm{SU}(4)$ and vanishes for $\mathrm{SU}(2)$, so at dimension six the survivor sets differ even though the mass verdict does not.

## One-Sentence Version

Because a connection transforms with an inhomogeneous derivative term, no local group — abelian or not, of any dimension — admits a mass term for it, and that one group-blind verdict is why four sectors' actions share their short list while differing in everything else.

## What This Simplification Omits

- The audit framing about one action per force and the shape-of-the-article paragraph, the summary of notation, the summary, and the further reading.

Kept: the inhomogeneous law, the three-part expansion with the partnerless cross term, the infinitesimal variation and the $m=0$ conclusion, the tensor-versus-connection qualification; the four-case table, all four corpus quotations, the abelian weakness and the electroweak mass route; the Proca density, the Lorenz-condition consequence and the anti-gauge reading; the invariant-ring statement with $d_{abc}\equiv0$, the dimension-four versus dimension-six contrast, the Majorana reality types and the Casimir normalisation; and all three disclaimers plus the group-decides-nothing correction.
