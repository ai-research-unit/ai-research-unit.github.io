# __Fermion Masslessness Above $M_{\mathrm{VR}}$: One Coefficient Set to Zero, Four Dirac Masses, and One Ratio Preserved__

----> <a href="../articles_physics_simplified/fermion-masslessness-above-m-vr-one-coefficient-set-to-zero-four-dirac-masses-and-one-ratio-preserved_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The phase's fermions are massless. Is that a theorem, the way the fifteen connections' masslessness is a theorem, or a number somebody wrote as zero? The two answers differ in what they cost and in what they can be contradicted by, and the corpus's ledger has to say which one it is using.

**The answer.**

| item | statement | kind |
| --- | --- | --- |
| the mass term | exists: $\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1$ has a singlet | algebra |
| its coefficient | set to zero by the ledger | declaration |
| what forbids it | nothing in $\mathrm{SU}(4)$ | absence of a symmetry |
| what keeps it zero | $\bar\xi\xi$ is the only dimension-three bilinear, so the mass renormalises multiplicatively | structure |
| the four Dirac masses | all zero, one coefficient | arithmetic |
| what the zero buys | the ratio $3:1:1:1$ below the restructuring | consequence |

One coefficient, written as zero. The four Dirac fields of the phase are massless because that coefficient is zero and for no other reason: the group admits the term, the phase has no chiral symmetry to forbid it, and no vacuum is available at this scale to generate it through the Yukawa coupling.

**The strongest objection, stated first.** If the term is admitted, calling the fermions massless is a choice and not a property, and a choice can be reversed. That is correct, and this article does not soften it. What it does is separate three questions the phrase "the fermions are massless" runs together: whether the term is allowed, whether the zero is stable once written, and what the zero buys. The answers are yes, yes, and one exact ratio.

**Status.** The algebra is exact: the singlet exists, it is unique, and the mass it produces is the same on every line. The stability of the zero is a property of the renormalised theory and is stated with its limiting case. The value of the coefficient is nowhere in the corpus and nothing here supplies one.

What this article does not do. It does not treat the connections or the scalar; their verdicts are theorems and parameters of a different kind. It does not compute a mass. And every statement above the restructuring line holds at $E>M_{\mathrm{VR}}$, where the group is $\mathrm{SU}(4)$ and the vacuum is $\Xi=0$.

## The One Invariant Bilinear

Write the fermions as $\xi$ in the $\mathbf4$ and $\bar\xi$ in the $\bar{\mathbf4}$, one Weyl field in the $\mathbf4$ and one in the $\bar{\mathbf4}$ per line. A mass term contracts two fermions to a Lorentz scalar and to nothing else, so it needs a singlet in the product of the two representations they carry. There are three products to try.

| product | decomposition | singlet? | what it would give |
| --- | --- | --- | --- |
| $\mathbf4\otimes\mathbf4$ | $\mathbf{10}\oplus\mathbf6$ | no | no Majorana mass |
| $\bar{\mathbf4}\otimes\bar{\mathbf4}$ | $\bar{\mathbf{10}}\oplus\bar{\mathbf6}$ | no | no conjugate Majorana mass |
| $\mathbf4\otimes\bar{\mathbf4}$ | $\mathbf{15}\oplus\mathbf1$ | **yes** | one Dirac mass |

The dimensions check the table without any table of representations: $4\times4=16=10+6$ and $4\times4=16=15+1$. The antisymmetric part of two fours is six-dimensional, the symmetric part ten, and neither contains the singlet; only the mixed product does, and there the singlet is the trace.

**Why the singlet is the trace, and what that fixes.** The invariant in $\mathbf4\otimes\bar{\mathbf4}$ is $\delta^{\alpha}{}_{\beta}$, so the mass term is

$$
m\,\bar\xi_{\alpha}\xi^{\alpha}+\text{h.c.},
\qquad \alpha\in\{t,x,y,z\},
$$

and the sum over $\alpha$ is forced. A mass matrix carrying the adjoint index would contract $\bar\xi\,T_{a}\xi$, which is not a singlet; so the mass matrix is proportional to the identity in the quartet index and carries no index of the group at all. Two consequences follow at once, and both are used below.

- The mass is **one number**, not sixteen: the fifteen of $\mathbf{15}$ cannot enter a fermion bilinear, so no component of the adjoint can be a fermion mass.
- The mass is **the same on the four lines**. Above the restructuring there is no diagonal to break the degeneracy, so four Dirac masses move together or not at all.

A phase rotation of $\xi$ against $\bar\xi$ removes the phase of $m$, so the physical content of the coefficient is one real number, its modulus. Writing $m=0$ is therefore one statement and not four, and the four masses it sets to zero are degenerate at zero.

**What the count of bilinears excludes.** There is exactly one gauge-invariant fermion bilinear of dimension three. A fermion has dimension $\tfrac32$, so two fermions without derivatives have dimension three, and the Lorentz-scalar options are $\bar\xi\xi$ and $-i\bar\xi\,\xi\,\vec e_z$, which are the same mass term up to a chiral rotation of the fields. The tensor $\bar\xi S_{\imath\jmath}\xi$ is dimension three as well but carries two Lorentz indices, so it is not a mass; it becomes an operator of dimension five when contracted with a field strength, and dimension five is outside the phase's list. The closure of the term list is the same counting applied to the whole density.

## What the Group Permits and What It Does Not Say

The term is invariant, and its invariance is one line. Under a local transformation $\xi\mapsto U\xi$ and $\bar\xi\mapsto\bar\xi U^{\dagger}$ with $U\in\mathrm{SU}(4)$,

$$
\bar\xi_{\alpha}\xi^{\alpha}\mapsto\bar\xi_{\alpha}\bigl(U^{\dagger}U\bigr)^{\alpha}{}_{\beta}\xi^{\beta}=\bar\xi_{\alpha}\xi^{\alpha},
$$

because the contraction is the trace of $U^{\dagger}U=\mathbb1$. So the singlet is invariant under the group and under the local version of it, and the mass term raises no objection anywhere in the phase.

**The comparison with the connections, in one paragraph.** The vector's zero is a theorem and the fermion's is not, and the difference is visible in the same manipulation. The mass term of a connection, $\tfrac12m^{2}A_{a,\imath}A_{a,\imath}$, is also a group singlet; what destroys it is the inhomogeneous piece of the local shift, which contributes a term linear in $A_{a,\imath}$ that no quadratic can cancel. No such piece exists for a fermion, because a fermion transforms homogeneously. Homogeneous transformation, invariant bilinear, no obstruction: three statements that together mean the mass is permitted.

**What the group does not supply is a reason for zero.** A chiral gauge theory forbids the Dirac bilinear outright, because the left-handed and right-handed fields sit in inequivalent representations and no invariant contraction exists. This phase is the opposite case: the content is vector-like, four copies of $\mathbf4\oplus\bar{\mathbf4}$, so each $\mathbf4$ has its $\bar{\mathbf4}$ beside it and the contraction always exists. Being vector-like is what makes the term writable; it is also what makes the phase parity-symmetric, and the two facts have one root.

So the honest sentence is short. **Nothing in $\mathrm{SU}(4)$ forbids the fermion mass, and nothing in the phase requires it.** The zero is a declaration of the ledger, of the same kind as the sign of $\mu_{\Xi}$, and it is recorded as a declaration wherever the corpus states it.

## Three Reasons the Coefficient Is Zero

A declaration needs a reason even when it cannot have a proof. Three are available, and they are of different strengths: one is a constraint from data, one is a statement about where mass is made, and one is a statement about what the phase can predict.

### The Observed Spectrum and the Bound

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The phase has one scale, and it is bounded below and not fixed. The corpus's one-sided bound from the leptoquark sector is $M_{\mathrm{VR}}\gtrsim8.17\times10^{-15}$, which puts a scalar sitting at the scale at $8.25\times10^{-15}$, that is $4.9\times10^{8}$ electron masses.

A fermion mass at the phase's own scale would sit at that order, and the observed fermion masses sit nine orders below it at the bound and further below it if the scale is higher. Setting $m=0$ costs one number and no tuning. Setting $m$ to a part in $10^{9}$ of the primordial scale so that the electron comes out right costs a coincidence, and a coincidence is not a statement a ledger can carry. Between a choice that can be printed and a tuning that cannot, the phase prints the choice.

### The Yukawa Channel and the Single Source of Mass

The second reason is structural and the corpus prints it first. The Yukawa coupling $\bar\xi\,\Xi\,\xi$ is the only other channel through which a fermion can acquire a mass, and at $\langle\Xi\rangle=0$ it contributes nothing. Above the restructuring the scalar's minimum is the origin, so the Yukawa is present in the action and inert in the spectrum.

That gives the phase two zeros of two different kinds, and they are independent. The first is a coefficient, $m=0$. The second is a property of the phase, $\langle\Xi\rangle=0$, and it would hold even if $m$ were not zero: a Yukawa with no condensate is a four-point vertex, not a mass. The fermions are therefore massless twice over, once because the number is zero and once because the only mechanism that could make a mass has nothing to act on.

The consequence for the ledger is that the phase has exactly one source of fermion mass, and it is downstream. Above $M_{\mathrm{VR}}$ the source is switched off; below it the same coupling produces the whole mass matrix. A bare $m\neq0$ would give the theory two sources and no rule to relate them.

### The Ratio

The third reason is the one that is usually left implicit and is the strongest. Below the restructuring the scalar takes the value $v\operatorname{diag}(-3,1,1,1)$ and the same Yukawa gives the four Dirac masses

$$
m_{\alpha}=y\,v\,D_{\alpha},
\qquad D=\operatorname{diag}(-3,1,1,1),
$$

so the sector predicts one ratio, $3:1:1:1$, from one complex number of which only the modulus $|y|$ is physical. A nonzero bare mass adds to all four entries equally, because the mass is proportional to the identity in the quartet index, and the four eigenvalues become $-3yv+m$ and $yv+m$ three times. The ratio is then

$$
\frac{m_{\ell}}{m_{q}}=\left|\frac{3yv-m}{yv+m}\right|,
$$

which is a function of an unmeasured ratio and not a prediction. Setting $m=0$ is what leaves the sector with one parameter and one number to say. This is the sharpest statement of the three: the zero above the restructuring is what the ratio below it is bought with.

## Why the Zero Stays Zero

A coefficient set to zero at one scale is not yet a massless fermion: it has to stay zero. Here the phase is better off than the phrase "chosen, not protected" suggests, and the qualification is worth stating precisely.

### The Operator Is Unique

The mass is the coefficient of the only gauge-invariant fermion bilinear of dimension three, so it cannot mix with anything. There is no second operator of the same dimension and the same quantum numbers for it to run into, and the mass is therefore multiplicatively renormalised:

$$
\frac{d m}{d\ln\mu}=\gamma_{m}\,m ,
\qquad \gamma_{m}=\gamma_{m}\bigl(g_{4},y\bigr).
$$

A multiplicative flow has $m=0$ as a fixed point, so a zero written at one scale is zero at every scale. The warrant is the uniqueness of the operator, not a symmetry: the phase has none that acts on the fermion bilinear. And the warrant is exactly what would fail if the content changed — a gauge-singlet fermion added to the list would bring a second dimension-three operator with it, the two would mix, and the zero would stop being a fixed point.

### The Yukawa Cannot Generate It

The second warrant is the shape of the potential. A mass generated by the Yukawa needs a scalar tadpole: the diagram is two Yukawa insertions joined by a scalar propagator whose other end closes on the vacuum, and it is proportional to $\langle\Xi\rangle$. The phase's potential is declared even under $\Xi\to-\Xi$ and its minimum is at the origin, so the tadpole vanishes and the diagram vanishes with it. At $\langle\Xi\rangle=0$ the operator $y^{2}\bar\xi\Xi\Xi\xi$ is a four-fermion interaction and not a mass.

There is also no condensate to substitute for one. The phase declares no $\langle\bar\xi\xi\rangle\neq0$: a fermion condensate is a property of a vacuum, and above $M_{\mathrm{VR}}$ the only vacuum is the zero matrix. So neither of the two standard routes to a radiatively generated mass is open, and the zero of the classical action survives to every order in the loop expansion.

**What this does not claim.** It does not claim the zero is natural in the strongest sense. A chiral gauge symmetry would forbid the operator, and a forbidden operator has no coefficient to run. Here the operator exists and its coefficient is a fixed point: weaker than forbidden, stronger than unprotected. The distinction matters at the matching scale, and the section on what the zero costs says why.

## What the Zero Buys

Two things, and they are the reason the declaration is not arbitrary.

**One ratio, exactly.** With $m=0$ the mass matrix of the broken phase is $y\,v\,D$ and the ratio $3:1:1:1$ is exact, since the entries of $D$ are integers. A deviation of the ratio from three would be a measurement of $m/(yv)$, so the zero is falsifiable in a way that a small nonzero value would not be: the prediction is a number and not a range.

**One parameter, and no mixing.** The Yukawa sector is one complex number, and one number cannot form a commutator with itself. So the mass matrix is diagonal in the same basis in every sector, no unitary mismatch survives, and there is no mixing matrix and no $CP$ phase. A second source of mass would not necessarily restore a phase, but it would end the statement that the sector's whole content is one number.

## What the Zero Costs

**No chiral symmetry in the phase.** This is the honest cost and it is a property of the content, not of the declaration. A vector-like sector treats a module and its conjugate equally, so it cannot produce a parity-odd rate, and charge conjugation is a symmetry of the content rather than a broken one. The masslessness of the fermions does not add to that: the phase would be parity-symmetric with or without $m$.

**The zero is a fixed point, not a prohibition.** A vacuous statement would be that the fermions must be massless. The true statement is narrower: below the matching scale the coefficient runs multiplicatively from whatever value it is given, so a zero stays zero and a nonzero value stays nonzero. What sets the value is the matching at the highest scale, where the phase's own description ends.

**One number is not a prediction of the spectrum.** The zero says the fermions are massless above $M_{\mathrm{VR}}$; it says nothing about how heavy they are below it, since that is $y\,v$ and $y$ is free. A reader who takes "massless fermions" as a statement about the observed spectrum has moved two scales.

## The Boundary: the Zero Is Not Inherited

This section is a boundary statement and not a claim of the phase, and it is here because the phrase "the fermions are massless" is false below the line if it is read without a scale.

| stage | fermion mass | what sets it |
| --- | --- | --- |
| above $M_{\mathrm{VR}}$ | $0$ | $m=0$ and $\langle\Xi\rangle=0$ |
| below $M_{\mathrm{VR}}$ | $3v\lvert y\rvert$ and $v\lvert y\rvert$ | $\langle\Xi\rangle=v\operatorname{diag}(-3,1,1,1)$ |

So the phase's masslessness is not a property the fermions keep. The restructuring makes the mass, from the same coupling that was inert above it, and the four masses arrive in the ratio the zero was protecting. The sector's one quantitative statement, $m_{\ell}=3m_{q}$, is then falsified by the measurement: $m_{e}/m_{d}=0.109$ against a predicted $3$, a factor of about $27$.

The contrast with a chiral unification is worth one table, because it is the reason the two theories make different statements about fermion mass without either of them switching mass on and off.

| | this phase, $\mathrm{SU}(4)$ | Pati–Salam |
| --- | --- | --- |
| content per generation | $\mathbf4\oplus\bar{\mathbf4}$, vector-like | $(\mathbf4,\mathbf2,\mathbf1)\oplus(\bar{\mathbf4},\mathbf1,\mathbf2)$, chiral |
| bare bilinear | allowed, declined by hand | forbidden by the two weak factors |
| mass parameters | one complex number | three matrices |
| above the scale | massless | massless |
| below the scale | massive, ratio $3:1:1:1$ | massive, ratios fitted |

Both are massless above their scale and massive below it. The difference is not the existence of mass but the number of parameters that survive: one here, three there. That is also why the falsification here is sharp and the one there is not.

## Checks

1. The singlet. $4\times4=16=15+1$, so $\mathbf4\otimes\bar{\mathbf4}$ contains exactly one singlet.
2. The absence of a Majorana mass. $4\times4=16=10+6$, so $\mathbf4\otimes\mathbf4$ has no singlet, and the conjugate product likewise.
3. The invariance. $\bar\xi_{\alpha}\xi^{\alpha}$ maps to $\bar\xi U^{\dagger}U\xi=\bar\xi\xi$ under $\mathrm{SU}(4)$.
4. The index. The singlet is $\delta^{\alpha}{}_{\beta}$, so the mass is proportional to the identity in the quartet index and carries no adjoint index.
5. The parameter count. One complex $m$, one rephasing, one real modulus.
6. The degeneracy. Four Dirac masses equal because the mass is proportional to $\delta^{\alpha}{}_{\beta}$.
7. The dimension. Two fermions of dimension $\tfrac32$ give three, so the mass is the only Lorentz-scalar bilinear of dimension three.
8. The exclusion of the tensor. $\bar\xi S_{\imath\jmath}\xi$ carries two Lorentz indices and needs a field strength, so it is dimension five.
9. The eigenvalues. With $\Xi=v\operatorname{diag}(-3,1,1,1)$ and a bare mass, the masses are $-3yv+m$ once and $yv+m$ three times.
10. The ratio at zero. $(3yv-0)/(yv+0)=3$, exactly.
11. The ratio away from zero. $m=0.2\,yv$ gives $2.8/1.2=2.33$, so the prediction is destroyed by a small bare mass.
12. The fixed point. Multiplicative renormalisation, $dm/d\ln\mu=\gamma_{m}m$, so $m=0$ is preserved.
13. The tadpole. The potential is even in $\Xi$ and its minimum is the origin, so $\langle\Xi\rangle=0$ and no Yukawa mass is generated.
14. The counting of states. Eight Weyl fields at two states each is sixteen, which is four Dirac fields at four states each, the same content the coefficient $b_{0}$ counts as $N_{f}=4$.
15. The fermion term of the beta function. $-\tfrac43\cdot\tfrac12\cdot4=-\tfrac83$, which is the same four Dirac fields.

## Summary

The phase's fermion mass term exists. $\mathbf4\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1$ contains one singlet, the singlet is the trace, and the mass it builds is one number, the same on the four lines, with no adjoint component. Nothing in $\mathrm{SU}(4)$ forbids it: the content is vector-like and the contraction is invariant.

The coefficient is set to zero. Three reasons, of different kinds: the observed masses sit nine orders below the phase's own scale at the bound, the Yukawa is inert at $\langle\Xi\rangle=0$ so the phase has one source of fermion mass and it is downstream, and the ratio $3:1:1:1$ below the restructuring is exact only when the bare mass vanishes.

The zero stays zero. The mass is the only gauge-invariant fermion bilinear of dimension three, so it renormalises multiplicatively and $m=0$ is a fixed point; the Yukawa needs a tadpole to generate a mass and the potential's even minimum supplies none. That is weaker than a symmetry that forbids the term and stronger than no protection at all.

What it buys is one exact ratio and one parameter. What it costs is that the phase has no chiral symmetry, so its fermions are massless and its world is parity-symmetric, and a matching at the highest scale could set the coefficient to anything. And the masslessness is not inherited: below $M_{\mathrm{VR}}$ the same coupling makes four masses in the ratio $3:1:1:1$, which the measurement rejects by a factor of about $27$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\xi_{\alpha}$, $\bar\xi_{\alpha}$ | the Weyl fields in the $\mathbf4$ and the $\bar{\mathbf4}$, one each per line |
| $\alpha$ | the quartet index, $\alpha\in\{t,x,y,z\}$ |
| $m$ | the coefficient of the Dirac bilinear, set to zero; one real modulus after rephasing |
| $\Xi$ | the Hermitian $4\times4$ scalar, $\mathbf{15}\oplus\mathbf1$ |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, the direction of the restructuring's vacuum |
| $y$ | the single Yukawa number, one complex entry reduced to $\lvert y\rvert$ |
| $\gamma_{m}$ | the anomalous dimension of $\bar\xi\xi$, a function of $g_{4}$ and $y$ |
| $M_{\mathrm{VR}}$ | the restructuring scale, bounded below, not fixed |

## Further Reading

- [The Eight Weyl Fields Above $M_{\mathrm{VR}}$](the-eight-weyl-fields-above-m-c.html). The same content, with the vector-like pairing and the assumption of masslessness stated as a ledger row.
- [The Mass Content Above $M_{\mathrm{VR}}$](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html). The three sectors' verdicts side by side.
- [Classification of the Fermions in the Primordial Model](classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp.html). Why the content is closed under $C$ and $CP$.
- [The Closure of the Term List](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html). Why one bilinear of dimension three exists and not two.
- [The Yukawa Sector of the Primordial Model](the-yukawa-sector-of-the-primordial-model-one-number-and-its-modulus.html). The one number, the ratio $3:1:1:1$, and the factor $27$.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The even minimum at the origin that keeps the Yukawa inert.
- [The Restructuring of the Primordial Model](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html). Where the four masses are made.
- [The Hierarchy Problem and Naturalness](the-hierarchy-problem-and-naturalness.html). The corpus's statement that a fermion mass is technically natural; this article's fixed-point argument reproduces it without a chiral gauge symmetry.
