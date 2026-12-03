# __The Solutions of the Case With No Force: Three Dispersions, Thirty Modes and the Elliptic Cosine__

----> <a href="../articles_physics_simplified/the-solutions-of-the-case-with-no-force_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The field equations of the case are three equations of three different kinds. What are their solutions, and what does the answer add to the equations themselves?

**The answer.**

$$
\boxed{\;\text{three dispersions, thirty transverse connection modes, and one exact nonlinear solution — the elliptic cosine of the trace direction.}\;}
$$

**Two statements.** The solutions are few and they are read on one background: the vacuum $\Xi=0$ with every connection zero. And the one exact nonlinear solution is a property of the quartic, not of the coupling: it exists because the quartic survives, and its frequency shifts with amplitude, which is the only amplitude-dependent quantity in the case.

**The scope.** Above $M_{\mathrm{VR}}$, at $g_{4}=0$. The equations themselves are [the field-equation article](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html)'s, and this article does not re-derive them: it places each solution under the carrier that owns it, states the counting that the placement makes visible, and adds the one reading the equations do not state — that the case's solution space has a single background and no nonlinear structure beyond one homogeneous direction.

**Position.** The solutions slot of *Biquaternion Universe Particle Primordial Model Force-Free*. It is a shelf and not a stage: a solution is not a case, and a case is not a solution. The case is the value $g_{4}=0$ and stands in the origin article; the solutions here are what that value's equations do on a stated background.

## One Background

A solution is the field equation read on a background, and the case has exactly one distinguished one:

$$
\Xi=0,\qquad A_{a,\imath}=0,\qquad \xi=0 .
$$

**Why the vacuum is the background.** It is the point at which the fermion mass matrix vanishes, the potential's gradient vanishes, and the connection equation is satisfied trivially. Every dispersion below is a linearisation about it, and the one nonlinear solution is a reduction that starts from it and stays on a single direction.

**What is not a background here.** A constant connection is a gauge orbit, not a background: at $g_{4}=0$ a constant $A$ is pure gauge, so it carries no field strength and no energy, and it cannot serve as the state about which something is expanded. A condensate $\Xi\propto\mathbb{1}$ is not a background either, because above $M_{\mathrm{VR}}$ nothing takes a vacuum; it is a solution, and the elliptic cosine is the statement of what it does.

**The consequence for the slot.** Because there is one background, this category has no "solutions in a medium", no "solutions on a domain wall", and no "solutions in a thermal bath" as separate objects. Those are the parent's or the corners' business, and the shelf says so rather than inventing cases.

## Three Dispersions

| carrier | dispersion | count | mass |
| --- | --- | --- | --- |
| fifteen connections | $k^{2}=0$ | $15$ fields, $2$ polarisations each | $0$ |
| eight Weyl fields | $k^{2}=0$ | $8$ fields, $16$ states | $0$ |
| fifteen traceless scalars | $k^{2}+\mu_{\Xi}=0$ | $15$ | $\mu_{\Xi}$ |
| the scalar trace | $k^{2}+m_{t}^{2}=0$ | $1$ | $m_{t}^{2}=\mu_{\Xi}+4\mu_{s}$ |

**Two of the three are the same dispersion and they are not the same sector.** The connections and the Weyl fields both satisfy $k^{2}=0$, and the coincidence is exact: neither has a mass, the connection because the local redundancy forbids one and the fermion because the mass matrix vanishes in the vacuum. A reader who merges them into "the massless sector" loses the distinction that matters for every later article: the connection's two polarisations are two of a vector, the fermion's are two of a Weyl field, and the counting is $30$ against $16$.

**The scalar's two masses are one split.** The fifteen traceless directions sit at $\mu_{\Xi}$ and the trace at $\mu_{\Xi}+4\mu_{s}$, and the four is $\operatorname{tr}\mathbb{1}$: it comes from taking the trace of the matrix equation, not from a coefficient. The split is therefore exactly degenerate on the traceless block and exactly one-dimensional on the trace, at every $g_{4}$.

**What the dispersions do not contain.** No dispersion depends on $g_{4}$, because no dispersion could: the coupling is gone from the equations. There is no longitudinal branch, no plasmon-like mode, and no Debye mass, since each of those would require the coupling or a charge and the case has neither.

## Thirty Modes and the Missing Longitudinal One

The connection sector has fifteen fields, each with two transverse polarisations, and the count of physical modes is

$$
15\times2=30 .
$$

**The third polarisation is a gauge orbit, not a mode.** The general solution of $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}=0$ is a transverse wave plus a gradient, and the gradient is the orbit of the fixing. That is the no-Proca statement read as a statement about the solution space rather than about a coefficient: the longitudinal part is not a particle because it is not gauge-invariant, and no mass can be added without turning it into one.

**The count is the same as the parent's and the reason is not.** At nonzero coupling the connection sector also has two polarisations per label after the fixing; the difference is that the parent's count is the count of a *massless* sector whose modes interact, and this case's is the count of a free one. The number survives the value; the content of the number does not.

**Exact superposition.** The connection equation is linear, decoupled and sourceless, so any sum of transverse waves is a solution at any amplitude, with no small-amplitude restriction and no interaction between labels. This is the only sector of the case where that is true, and the contrast with the scalar sector is the subject of the next section but one.

## The Elliptic Cosine

The scalar equation is nonlinear, but one direction closes: $\Xi=c(t)\,\mathbb{1}$. Writing $\tau=\operatorname{tr}\Xi/\sqrt2=2\sqrt2\,c$, the equation becomes a single anharmonic oscillator,

$$
\ddot\tau+m_{t}^{2}\tau+\frac{\Lambda_{4}}{4}\tau^{3}=0,
\qquad
\Lambda_{4}=\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4},
$$

and it is solved exactly by a Jacobi cosine,

$$
\tau(t)=A\,\mathrm{cn}(\Omega t,\kappa),
\qquad
\Omega^{2}=m_{t}^{2}+\frac{\Lambda_{4}}{4}A^{2},
\qquad
\kappa^{2}=\frac{\Lambda_{4}A^{2}}{8\Omega^{2}} .
$$

**Three limits carry the reading.**

- **Small amplitude.** $\kappa\to0$ and $\mathrm{cn}\to\cos$, so $\tau\to A\cos(m_{t}t)$: the linearised trace mode is recovered, which is the check that the nonlinear solution is the linear one continued rather than a new object.
- **The frequency shift.** $\Omega^{2}=m_{t}^{2}+\tfrac14\Lambda_{4}A^{2}$. For $\Lambda_{4}>0$ the frequency rises with amplitude, and this is the only place in the case where an amplitude-dependent quantity appears at all — the signature of the quartic, and the sharpest statement that the case is not free.
- **The modulus.** $\kappa\to1$ as the amplitude grows, and at $\kappa=1$ the cosine degenerates to a solitary profile. That is the boundary of the bounded oscillating family, not a solution inside it; the case has no soliton.

**What the solution is not.** It is homogeneous: one direction of sixteen, constant in space. It is not a bounce, not a domain wall, not a condensate with a position-dependent profile, and not a closed-form general solution — the quartic couples the trace to the traceless part, so the matrix equation has no superposition principle and no Fourier decomposition that diagonalises it.

**The factor that a reader loses.** $\Lambda_{4}$ is defined as the coefficient the trace-direction equation actually has, and the entries $1,4,16,64$ are the ratios of the four monomials to $\operatorname{tr}\Xi^{4}$ on $\Xi=c\mathbb{1}$. The $\lambda_{3}$ entry is $16$ and not $4$ because its monomial carries two powers of the trace. The field-equation article tabulates the computation; this slot states the result and the reason it is not a coincidence.

## The Four Families, and Which Are Exact

| family | exact for the whole system? | what it costs |
| --- | --- | --- |
| connections alone, $\Xi=\xi=0$ | yes | nothing: the case's whole free content |
| scalar alone, $\xi=0$ | yes | nonlinear; only the trace direction closes |
| fermions in a prescribed $\Xi$ | no | the $\bar\xi\xi$ source is omitted |
| the coupled system | not known in closed form | an expansion in the Yukawa numbers |

**The connection family is exact at any amplitude.** Take $\Xi=0$, $\xi=0$ and any transverse wave: the connection equation is sourceless and satisfied, the scalar equation is satisfied by zero with no fermion bilinear to source it, and the fermion equation is satisfied by zero. This is the family the case's name is about, and it is the only one that is exact and free at the same time.

**The scalar family is exact and genuinely nonlinear.** With $\xi=0$ the matrix equation stands alone; it is not linearisable, and the trace direction is its only closed reduction.

**The fermion family is approximate by construction.** For a prescribed $\Xi$ the equation is linear in $\xi$, but the solution ignores the back-reaction of the bilinear source on the scalar. That is an omission, and it is the reason the table's third row is marked no: the Yukawa couples both ways, and the coupling is not small in any sense the case supplies.

**The coupled system has no closed form.** What can be said exactly is that the back-reaction is bilinear, so the coupled problem is a scalar equation with a quadratic fermion source, and any perturbative treatment expands in the Yukawa numbers rather than in the coupling — the coupling is gone and the small parameter has changed.

## What This Slot Adds

The field-equation article derives the equations, the dispersions, the count and the elliptic cosine. This article does not repeat any of them; it adds three things.

**The placement.** Each solution belongs to a carrier, and the table of §*Three Dispersions* is the placement: two sectors share a dispersion, the scalar splits in two, and the count of modes is a count of one sector only.

**The background statement.** The case has one distinguished background and no others, which is why the shelf has no solution "in a medium" and why the elliptic cosine is a solution rather than a condensate.

**The reading of the nonlinear solution.** The frequency shift is the quartic's signature; the degenerate modulus is the boundary of the family; and the absence of a general closed form is structural, not a gap in the literature.

**What the shelf is not.** It is not a stage: no equation is varied, no coefficient is fixed, and no case is introduced. A reader who wants the derivation follows the link; a reader who wants the inventory reads this page.

## Checks

1. There is one background, the vacuum $\Xi=0$, $A=0$, $\xi=0$.
2. Four dispersions: $k^{2}=0$ twice, $k^{2}+\mu_{\Xi}=0$ on fifteen, $k^{2}+m_{t}^{2}=0$ on one.
3. The connection count is $30=15\times2$, the third polarisation being a gauge orbit.
4. The fermion count is $16$ states, massless because $\mathbb{M}(0)=0$.
5. The scalar split is $15+1$ with masses $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$; the four is $\operatorname{tr}\mathbb{1}$.
6. No dispersion depends on $g_{4}$.
7. The elliptic cosine reduces to $\cos(m_{t}t)$ at small amplitude.
8. The frequency shift is the only amplitude-dependent quantity in the case.
9. $\kappa\to1$ is the boundary of the family and not a soliton.
10. Of the four families, two are exact, one is approximate by omission, and one has no closed form.

## Summary

The case's solutions are three dispersions and one exact nonlinear reduction. The connections and the Weyl fields are massless, the scalar splits $15+1$ with the two masses $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$, and the connection sector has thirty physical modes because the longitudinal part is a gauge orbit. The one closed-form nonlinear solution is the homogeneous trace mode, an elliptic cosine whose frequency rises with amplitude — the quartic's signature, and the case's proof that it is force-free and not free. The derivations are the field-equation article's; this page places them and reads them, and it states the one fact the equations do not: the case has a single background and no nonlinear structure beyond one direction.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $k^{2}$ | the invariant momentum square, $\varepsilon_{\imath}k_{\imath}k_{\imath}$ |
| $\mu_{\Xi},\mu_{s}$ | the two scalar mass parameters |
| $m_{t}^{2}$ | $\mu_{\Xi}+4\mu_{s}$, the trace mass |
| $\Lambda_{4}$ | $\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}$, the trace quartic |
| $\tau$ | $\operatorname{tr}\Xi/\sqrt2$, the trace coordinate |
| $A$, $\Omega$, $\kappa$ | amplitude, frequency and modulus of the elliptic cosine |

## Further Reading

- [The Field Equations of the Case With No Force](the-field-equations-of-the-case-with-no-force-fifteen-free-connections-one-matrix-wave-equation-and-sixteen-massless-weyl-systems.html). The derivations this article places.
- [The Particular Case With No Force](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html). The action, the two-point structures and the no-Proca argument.
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html). The $15+1$ split and the factor four.
- [Biquaternion Universe Particle Primordial Model Force-Free](../physics.html). The category.
