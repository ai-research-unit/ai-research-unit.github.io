# __The Density and the Action of the No-Scalar Case: The Two-Row Display, One Coupling and No Scalar__

----> <a
href="../articles_physics_simplified/the-density-and-the-action-of-the-no-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What is the gauge-invariant integrand of the case, and what is the action?

**The answer.**

$$
\boxed{\;\mathcal L=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}
+\sum_{f}\bar\xi_{f}\Bigl(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\Bigr)\xi_{f},\qquad
D_{\imath}=\partial_{\imath}-ig_{4}\sum_{a}A_{a,\imath}t_{a}.\;}
$$

Two rows, one coupling, no mass parameter, no quartic, no Yukawa. The action is the four-volume integral of the
density. The theta term is a total derivative and is written outside the two rows.

**What is new relative to the parent.** Nothing in the two rows is new: they are rows $1$ and $2$ of the
parent's eleven, transcribed with their coefficients unmoved. What is new is the *absence* of rows $3$ to $11$
and the fact that the quadratic part of the density is not the whole of the dynamics: the connection's kernel is
not invertible, and that is a statement about the path integral rather than about the force.

**Position.** Third article of *Biquaternion Universe Primordial Model No-Scalar*. It writes the density the
origin article counted and defers the promotion — the gauge fixing, the ghosts and the determinants — to *The
Promotion*, the variation to *The Field Equation* and the running to *What the Coefficient Is For*.

## The Two Rows

**Row $1$: the curvature.** The gauge row is

$$
\mathcal L_{1}=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath},
\qquad
F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}
+g_{4}\sum_{b,c}f_{abc}A_{b,\imath}A_{c,\jmath}.
$$

The sum over $a$ runs over the fifteen generators; the sum over $\imath,\jmath$ over the four coordinates. The
$\tfrac14$ is the normalisation that makes the quadratic part $\tfrac12(\partial A)^{2}$ on each of the fifteen,
and it is the parent's. Squaring the curvature produces three terms: the kinetic term $(\partial A)^{2}$, the
$AAA$ structure from $\partial A\cdot A^{2}$ and the $AAAA$ structure from $A^{4}$.

**Row $2$: the fermions.** The fermion row is

$$
\mathcal L_{2}=\sum_{f}\bar\xi_{f}\Bigl(\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\Bigr)\xi_{f},
\qquad
D_{\imath}\xi_{f}=\partial_{\imath}\xi_{f}-ig_{4}\sum_{a}A_{a,\imath}t_{a}\xi_{f},
$$

with $\bar\xi_{f}$ in the conjugate representation, where the derivative acts with $-t_{a}^{*}$. The index
$f=1,\dots,8$ runs over the Weyl fields; the sum is over eight summands and sixteen states. Expanding the
covariant derivative gives the kinetic term $\bar\xi\, i\varepsilon\!\cdot\!\mathbf{g}\partial\,\xi$ and the
$\bar\xi A\xi$ structure.

**The multiplicities.** The corpus writes the two rows as $15\,\mathcal L_{\mathrm{conn}}$ and
$16\,\mathcal L_{\mathrm{Weyl}}$, where the fifteen counts the generators and the sixteen counts the states.
The two counts are the trace over the adjoint and the helicity doubling, and neither is a summand of the other.

**The relative normalisation.** The two rows have independent normalisations fixed by the gauge principle and
by the canonical fermion kinetic term. There is no relative coefficient the case can vary: a change of the
fermion's normalisation is a field redefinition $g_{4}\to g_{4}/Z$, and the physical content is the pair
$(g_{4},Z)$ only through the combination that multiplies the vertex. The case fixes $Z=1$ by declaring the
fermion kinetic term canonical.

## One Coupling, No Parameters

**The gauge principle.** Minimal coupling replaces $\partial_{\imath}$ by $D_{\imath}$ in the fermion kinetic
term and fixes the $\bar\xi A\xi$ vertex's coefficient to $-ig_{4}$ with no freedom. The same $g_{4}$ sits in
the curvature, so the gauge self-couplings and the fermion coupling are one number. That is the content of *one
coupling*: not that the case has few parameters, but that the vertices are tied.

**The parameter set.** $\{g_{4}\}$. There is no $\mu_{\Xi}$, no $\mu_{s}$, no $\lambda_{1}$ to $\lambda_{4}$,
no $y$, no $y'$. The bare mass is a structure whose coefficient is the declared zero, and a declared zero is
not a parameter: it costs nothing to specify and it is not measured. The theta angle is removable and is not a
parameter either.

**What the coupling is not.** It is not a background field, not a Lagrange multiplier and not a coupling
constant of a truncated expansion: it runs, and the running is the case's central number. The case does not set
it to zero, which would be the force-free leaf, and does not send it to infinity, which would be a strong-
coupling limit the phase never reaches.

## The Theta Term Outside the Rows

**The structure.** The theta term is

$$
\mathcal L_{\theta}=\frac{\theta_{4}g_{4}^{2}}{32\pi^{2}}\sum_{a,\imath,\jmath}F_{a,\imath\jmath}
\tilde F_{a,\imath\jmath},
\qquad
\varkappa=\frac{1}{32\pi^{2}}\int\mathrm d^{4}r\sum_{a,\imath,\jmath}F\tilde F\in\mathbb Z,
$$

so the action contains $\theta_{4}\varkappa$ and nothing else from this structure.

**Why it is outside the two rows.** It multiplies a total derivative, so it has no local dynamics: it depends on
the topology of the configuration and not on the field's values. Writing it inside a row would suggest that it
carries a vertex, and it does not: it carries a boundary term and an integer.

**Why it is removable.** The fermion measure is not invariant under a chiral rotation when the axial anomaly is
nonzero, and the rotation shifts $\theta_{4}$ by the anomaly coefficient. In this case every fermion is
massless, so the rotation costs nothing in the mass terms — there are none — and the angle can be rotated to
zero. The case is the theta-zero case by the axial rotation and not by a choice of parameter.

**Why it is still stated.** Because the statement "the angle is removable" is a statement about the content and
not a convention. The parent has the same structure and the same removable angle; the scalar leaves inherit it;
the case states it once and does not use it again.

## The Action

**The functional.**

$$
S[A,\xi,\bar\xi]=\int\mathrm d^{4}r\;\mathcal L
=\int\mathrm d^{4}r\Bigl(\mathcal L_{1}+\mathcal L_{2}\Bigr).
$$

The integral is over the four-volume of the phase, with the corpus's unit metric and its $\varepsilon$-weighted
contraction. No boundary term is added: the case's configurations are the ones that fall off, and the instanton
sector is treated by the theta vacuum and not by a boundary counterterm.

**What varies.** The connection and the fermion, independently. There is no scalar to vary, so the case's
variation produces two equations and not three; the third equation of the parent is not set to zero, it is
absent.

**What the action is not.** It is not the gauge-fixed action: the gauge-fixing term and the ghost term are
added to make the path integral and are not part of the force. It is not the effective action: the case's
one-loop effective action is the running of $g_{4}$, and it is *What the Coefficient Is For*'s subject. And it
is not the parent's action with a parameter sent to infinity: it is a different functional on a different field
space.

## The Conventions, Once

**The signs.** The curvature's square enters with $-\tfrac14$ because the corpus's Euclidean continuation makes
$\sum F F$ positive: the action is a sum of squares and the density's sign is the one that gives a positive
kinetic term for each of the fifteen connections. A Lorentzian reading flips the overall sign and no ratio.

**The metric.** All indices are low, and the metric is the unit one. That is why the row is written
$\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ and not $F_{a,\imath\jmath}F_{a}^{\ \imath\jmath}$:
with the unit metric the two writings coincide and the first is the one that shows the sum of squares.

**The $\varepsilon$ weight.** The fermion row carries $\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}} D_{\imath}$,
the corpus's weighted contraction, with $\varepsilon$ the sign pattern that makes the bilinear
Hermitian in the biquaternionic representation. The weight is the parent's and is not a choice the case makes.

**The generator normalisation.** $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ fixes the adjoint's
normalisation, hence the coefficient of the cubic and quartic self-couplings, hence the value of $g_{4}$ that a
measurement would quote. The normalisation is the parent's; the case does not rescale it.

**Why the conventions are stated here and nowhere else.** Because every other article of the category quotes the
two rows and inherits these five choices. The article that fixes them is the article that writes the rows, and
the later articles refer to this one.

## The Action's Dimensions

**The assignments.** With $\frac{1}{2\pi}=c=1$ and the corpus's unit metric, $[r]=-1$, $[A]=1$, $[\xi]=\tfrac32$, and
$[g_{4}]=0$: the connection is a vector potential and the fermion is a spinor of dimension three halves.

**The consequence.** Every term of the two rows has dimension four, and the only dimensionful quantities in the
case are the coordinates. There is no mass parameter, no vacuum expectation value and no scale: the action is
invariant under $r\to\lambda r$ with the fields scaled accordingly.

**Where the scale comes from.** From the regulator and from the boundary condition. The renormalisation scale
$\mu$ is the regulator's, and $M_{\mathrm{VR}}$ is the phase's; neither is in the density. That is the case's
version of dimensional transmutation's absence: with $b_{0}=12$ the coupling runs and a scale is generated
dynamically, but the density does not contain it.

**What the dimensions forbid.** A term of dimension two or three would be a mass or a cubic coupling; the case's
admissible list has neither, and the reason is dimensional and not aesthetic. The parent's mass rows are the
dimension-two terms, and the case's absence of them is the absence of dimensionful parameters.

**The counting check.** Two rows, dimensions four each, one dimensionless coupling: the action's parameter count
is one and its dimension count is zero. A reader who wants a second number will not find one in the density.

## The Expansion in $g_{4}$

**The three orders.** Expanding both rows in powers of the connection gives a free part (quadratic in the
fields), a cubic part (one power of $A$ in the fermion row and the $AAA$ structure in the gauge row) and a
quartic part (the $AAAA$ structure alone: the fermion row is linear in the connection and contributes no contact
term).

**What the expansion is.** It is the only expansion the case has. There is no derivative expansion (no
higher-derivative terms are admitted), no large-$N$ expansion (the group is fixed at four), and no mass
expansion (there is no mass). The coupling's expansion is the perturbative series, and everything the case
computes is a coefficient of it.

**Where it stops.** At the order where the running's logarithm competes with the tree: the one-loop term is
$g_{4}^{4}\ln$, and the series is asymptotic in the infrared because $g_{4}$ grows. The article states the
orders and the regime, and the coefficient article states the number.

**What the expansion is not.** It is not an expansion of the truncation. The case is not the parent at small
$g_{4}$; it is a different content at any coupling. The two expansions are different objects, and the article
keeps the words apart.

## The Quadratic Kernels

**The connection's kernel is not invertible.** Expanding $\mathcal L_{1}$ to second order in $A$ gives a kernel
that annihilates every pure gauge direction, $A_{\imath}=\partial_{\imath}\alpha+\ldots$: the orbit is a flat
direction of the quadratic form. The kernel is therefore not invertible, and the propagator does not exist until
a representative is chosen.

**What the choice costs.** Choosing a representative — the Lorenz-type condition
$\sum_{\imath}\partial_{\imath}A_{a,\imath}=0$, implemented with the parameter $\zeta$ — makes the kernel
invertible and breaks the local invariance. Restoring it requires the ghost fields $c_{a},\bar c_{a}$ and the
ghost term, fifteen of them. Both the fixing and the ghost are statements about the path integral: they are the
promotion's, and they are not physical terms of the density.

**The fermion's kernel is the Dirac operator.** $\mathcal K_{f}=-i\varepsilon\!\cdot\!\mathbf{g} D$ is invertible for
a generic connection, and its determinant $\det(iD)$ is the case's central quantum object. It is the only matter
determinant the case has: the parent's scalar determinant is absent, and there is no Yukawa to couple the two.
This is the one place the case is structurally simpler than the parent, and it is why the chain of *The Chain*
integrates a single determinant.

**The boundary between classical and quantum.** The density is what the force writes; the gauge-fixed action is
what the quantisation writes. The article states the density and stops at the kernel, because the kernel's
non-invertibility is the first statement that needs a path integral to be meaningful.

## Three Readings of One Functional

**As a force.** Varying the action gives the two field equations of *The Field Equation*: the connection's and
the fermion's. The reading is the classical one, and its content is that the case's force is the gauge force.

**As a fluid.** Reading the connection's equation as a vorticity transport and the current as a source gives the
source-only fluid of *The Fluid Equations*. The reading does not add a term; it renames the same equation's
parts.

**As a measure.** Promoting the density to a path integral gives the determinants of *The Promotion* and the
chain of *The Chain*. The reading is the quantum one, and it is where the gauge orbit becomes the central
problem.

**Why the three agree.** Because they are three readings of one functional: no reading adds a row, and none
removes one. The case's simplicity is that the three readings are short; its content is that they are the
parent's readings restricted.

## What the Article Does Not Do

It does not derive the parent's eleven rows or the reduction that produces these two; that is [the complete
density
article](../articles_physics/the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html)'s.
It does not perform the Faddeev–Popov procedure, which is *The Promotion*'s. It does not vary the action, which
is *The Field Equation*'s. It does not compute the fermion determinant, which is *The Chain*'s. And it does not
state the theta term's anomaly coefficient, which is *The Gauge Identity, the Anomaly and the Axioms*'s.

## Checks

1. The density is two rows; rows $3$–$11$ of the parent are absent and not zeroed.
2. The multiplicities are $15$ (generators) and $16$ (states); neither counts the other.
3. One coupling $g_{4}$ everywhere: curvature, self-couplings, fermion vertex.
4. The parameter set is $\{g_{4}\}$; the bare mass is a declared zero and not a parameter.
5. The theta term is a total derivative; its integral is $\varkappa\in\mathbb Z$; the angle is removable.
6. The connection's quadratic kernel is not invertible; the orbit is its kernel.
7. The fixing breaks the local invariance and the ghost restores it; both are auxiliary.
8. The fermion kernel is the Dirac operator, invertible for generic $A$; its determinant is the only matter
determinant.
9. The action varies to two equations, not three.

## Summary

The case's density is the parent's rows $1$ and $2$ and nothing else: the curvature square and the massless
fermion kinetic term with minimal coupling, one coupling $g_{4}$, no mass parameter, no quartic and no Yukawa.
The theta term multiplies a total derivative, sits outside the rows, and is removable because every fermion is
massless; the parameter set is $g_{4}$ alone. The connection's quadratic kernel is not invertible — the gauge
orbit is its kernel — so the propagator and the ghost belong to the promotion and not to the density, while the
fermion's kernel is the Dirac operator whose determinant is the case's central quantum object.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal L_{1}$ | $-\tfrac14\sum F F$, the curvature row |
| $\mathcal L_{2}$ | $\sum_{f}\bar\xi_{f}(-i\varepsilon\!\cdot\!\mathbf{g} D)\xi_{f}$, the fermion row |
| $15\,\mathcal L_{\mathrm{conn}}$, $16\,\mathcal L_{\mathrm{Weyl}}$ | the multiplicities: generators and states |
| $\theta_{4}\varkappa$ | the theta action, an integer times an angle |
| $\zeta$ | the gauge-fixing parameter, not $\xi$ |
| $\det(iD)$ | the Dirac determinant, the only matter determinant |

## Further Reading

- [The Complete Lagrangian Density Above $M_{\mathrm{VR}}$: Eleven Structures, Seven Vertex Types and Fifteen Constants](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The parent's eleven rows.
- [The Complete Action of the Primordial Model: The Integral of the Density](the-complete-action-of-the-primordial-model-the-integral-of-the-density.html). The functional the rows integrate to.
- [Minimal Coupling and the Total Action With the Primordial Model](minimal-coupling-and-the-total-action-with-the-primordial-model.html). Why one coupling ties the vertices.
- [The Gauge Self-Couplings Above $M_{\mathrm{VR}}$: $AAA$, $AAAA$ and the Eighty Brackets](the-gauge-self-couplings-above-m-c-aaa-aaaa-and-the-eighty-brackets.html). What squaring the curvature produces.
- [The Promotion of the No-Scalar Case: Fifteen Vectors, Eight Weyl Fields and the Ghost–Fermion Determinant](the-promotion-of-the-no-scalar-case.html). The fixing and the ghosts.
