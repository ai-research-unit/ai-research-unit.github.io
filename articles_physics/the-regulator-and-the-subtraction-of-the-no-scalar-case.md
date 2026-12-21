# __The Regulator and the Subtraction of the No-Scalar Case: The Gauge and Fermion Counterterms__

----> <a
href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-the-no-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** How are the case's divergences regulated and subtracted, and which counterterms does it need?

**The answer.**

$$
\boxed{\;\text{dimensional regularisation; counterterms for }Z_{3}\ (A),\ Z_{2}\ (\xi),\ Z_{1}\ (\text{vertex}),
\ Z_{g}\ (g_{4}),\ Z_{\zeta}\ (\zeta);\ \text{no scalar counterterm of any kind}.\;}
$$

Four counterterms and the gauge parameter's. No scalar wave function, no scalar mass, no quartic, no Yukawa. The
fermion self-energy and the fermion–gauge vertex are the case's new divergences relative to pure Yang–Mills; the
gauge vacuum polarisation and the ghost self-energy are the parent's.

**What subtraction means here.** A divergence is a statement about a diagram, and a subtraction is a statement
about which part of the diagram is absorbed into a parameter. The case's parameters are $g_{4}$ and $\zeta$, so
the case's subtractions are the ones that keep those two finite; everything else is finite because there is no
other parameter to absorb a divergence.

**Position.** Eleventh article of *Biquaternion Universe Primordial Model No-Scalar*. It states the regulator and
the counterterms and defers the residue's identification to [the beta-function
article](../articles_physics/the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html),
the value to *The One-Loop Coefficient* and the scheme's field-redefinition reading to the scheme-dependence
article.

## The Regulator

**Dimensional regularisation.** The loop integrals are continued to $d=4-2\epsilon$ dimensions, the divergences
appear as $1/\epsilon$ poles, and the measure's dimension is compensated by the renormalisation scale $\mu$. It
is the parent's regulator, and it preserves the gauge invariance that a cutoff would break.

**What is regulated.** The fifteen connection loops, the fifteen ghost loops, and the fermion loop. Three
sectors and no fourth: there is no scalar loop to regulate, and the absence is not a truncation of the regulator
but of the content.

**What the regulator preserves.** The $\mathrm{SU}(4)$ invariance, the Ward–Slavnov–Taylor identity, and the
antisymmetry of the curvature. The first two are what make the counterterms' pattern the one below rather than
an arbitrary list.

**What it does not preserve.** Supersymmetry, which the case does not have, and the dimension-specific identities
of four dimensions, which are restored by the standard evanescent treatment. The article states the regulator and
does not re-derive the treatment.

## The Counterterms

**The table.**

| counterterm | absorbs | present in the parent? |
| --- | --- | --- |
| $Z_{3}$ on $\sum F F$ | the gauge vacuum polarisation | yes |
| $Z_{2}$ on $\bar\xi\,i\varepsilon\!\cdot\!\mathbf{g}\partial\,\xi$ | the fermion self-energy | yes |
| $Z_{1}$ on $\bar\xi A\xi$ | the vertex | yes |
| $Z_{g}$ on $g_{4}$ | the coupling's divergence | yes |
| $Z_{\zeta}$ on $\zeta$ | the gauge-parameter's running | yes |
| $Z_{\Xi}$, $Z_{\imath}$, $Z_{\lambda}$, $Z_{y}$ | the scalar's | **no** |

**The four that matter.** $Z_{3}$, $Z_{2}$, $Z_{1}$ and $Z_{g}$; $Z_{\zeta}$ follows from them and from the
Ward identity. Each is a single number at one loop, and the four are not independent: the Ward–Slavnov–Taylor
identity ties $Z_{1}$ to $Z_{2}$, and the coupling's counterterm is the combination
$Z_{g}=Z_{1}/(Z_{2}Z_{3}^{1/2})$.

**The ones that are absent.** $Z_{\Xi}$ would renormalise the scalar wave function; $Z_{\imath}$ the two masses;
$Z_{\lambda}$ the four quartics; $Z_{y}$ the two Yukawa couplings. None exists, because none of the parameters
exists. The absence is exact and not a limit.

**Why the count is smaller than the parent's.** The parent has nine counterterms and the case has five, of which
one is the gauge parameter's. The four that remain are the ones any gauge theory with fermions has.

## The New Divergences

**The fermion self-energy.** The one-loop diagram with one gauge propagator gives a divergence proportional to
$C_{F}$, absorbed by $Z_{2}$. In pure Yang–Mills there is no such diagram, so this is the case's first new
divergence relative to the parent's gauge sector.

**The fermion–gauge vertex.** The triangle with two fermion legs and one gauge leg gives a divergence absorbed by
$Z_{1}$. With the self-energy it forms the pair that the Ward identity ties.

**The gauge vacuum polarisation and the ghost self-energy.** Both are the parent's, with the parent's
coefficients; the fermion loop adds its contribution to the vacuum polarisation, and that addition is the
$-8/3$'s origin.

**The absence of a scalar's divergences.** The parent's $A\Xi\Xi$ and $AA\Xi\Xi$ diagrams, its quartic
self-energy and its Yukawa triangle have no counterpart. The case's divergence list is the parent's gauge and
ghost list plus the fermion's, and nothing else.

## The three strata' Contributions

**The split.** The pole's residue separates into the three regulated sectors:

| sector | diagram | contribution to $b_{0}$ | value |
|---|---|---|---|
| gauge | the connection's vacuum polarisation | $\tfrac{10}{3}C_{A}$ | $40/3=13.33$ |
| ghost | the ghost's vacuum polarisation | $\tfrac{1}{3}C_{A}$ | $4/3=1.33$ |
| fermion | the fermion loop | $-\tfrac{4}{3}T_{R}n_{f}$ | $-8/3=-2.67$ |
| total | | $\tfrac{11}{3}C_{A}-\tfrac{4}{3}T_{R}n_{f}$ | $12$ |

The gauge and ghost rows are the parent's and their sum is the $11/3\cdot4$; the fermion row is the one the
case shares with QCD; and the scalar's row — the $-2/3$ that the parent's sixteen real components contribute,
in both the traceless and the trace directions — is absent.

**Why the split is worth writing.** Because it names what each determinant does: the gauge loop antiscreens with
$40/3$, the ghost adds $4/3$ because it removes an unphysical mode that would otherwise have screened, and the
fermion screens with $8/3$. The case's twelve is a sum with three terms where the parent's eleven and a third is
a sum with four.

**The sign of each.** The gauge's is positive, the ghost's positive, the fermion's negative: antiscreening and
screening in the ratio $44/3:8/3=11:2$. The ratio is the case's, and it is why the coupling falls.

**What the scalar's row would have been.** $-2/3$, the parent's, and it would have moved the total from $12$ to
$34/3$. The subtraction's arithmetic is therefore a subtraction of one row and not a change of the other three.

## The Scale $\mu$ and What It Is Not

**The object.** $\mu$ is the renormalisation scale: the arbitrary dimension that dimensional regularisation
introduces so that $g_{4}$ can stay dimensionless in $4-2\epsilon$ dimensions. It is not a physical scale, not a
temperature, and not the boundary condition's $M_{X}$.

**The two scales' relation.** $M_{X}$ is where the imported value of $1/g_{4}^{2}$ is quoted; $\mu$ is where the
running is evaluated. The line $1/g_{4}^{2}(\mu)$ passes through the imported point by construction, so the
boundary condition is a point on the line and not a second parameter.

**Why the choice does not matter.** A change $\mu\to\mu'$ shifts $1/g_{4}^{2}$ by $(b_{0}/8\pi^{2})\ln(\mu'/\mu)$
and leaves every physical quantity unchanged: the change is a reparametrisation of the same line. The article
states the invariance once and does not repeat it in the coefficient article.

**What $\mu$ is not allowed to be.** It is not a cutoff: dimensional regularisation has none, and the poles are
not a short-distance scale's bookkeeping. A reader who reads $\mu$ as a physical threshold will find the case's
spectrum empty of thresholds, which is the masslessness's statement.

## The Checks the Calculation Must Pass

**Transversality.** The vacuum polarisation must have the form $(q^{2}g_{\imath\jmath}-q_{\imath}q_{\jmath}) \Sigma(q^{2})$,
with no longitudinal term. The check is the Ward identity's at one loop: the gauge and ghost
diagrams' longitudinal parts cancel, and the fermion loop's is transverse by the current's conservation.

**The ghost's coefficient.** The ghost's $1/3 C_{A}$ must come out of the ghost loop's own trace, and its value
is the parent's. A wrong sign would make the total $44/3+4/3-8/3$, which is not the case's number; the check is
therefore a check on the ghost's statistics.

**The fermion's sign.** The fermion loop's $-8/3$ must be negative: screening. The sign follows from the
fermion's anticommutation, and a scalar loop's would be the other one — the parent's scalar screens too, with a
smaller coefficient.

**The absence of a quadratic divergence.** The gauge and fermion sectors have none, and the case has no scalar
mass to absorb one. That is a check on the content and not on the algebra: a quadratic divergence would require a
dimension-two operator, and the case's admissible list has none.

**The total.** $40/3+4/3-8/3=12$, and the arithmetic must close stratum by stratum. The closure is the article's
last check and the coefficient article's first input.

## The Ward Identity

**The statement.** The Ward–Slavnov–Taylor identity relates the vertex's divergence to the self-energy's:
$Z_{1}=Z_{2}$ in the transverse, massless case, so the coupling's counterterm reduces to
$Z_{g}=Z_{3}^{-1/2}$ in the appropriate combination. That is why one number, not two, controls the running.

**Why it holds.** Because the current is conserved: the same covariant conservation that *The Field Equation*
derived from the Bianchi identity becomes, at the loop level, the identity that ties the vertex to the
self-energy. The case's current has no scalar piece, so the identity has no scalar term to carry.

**What it would be without it.** Two independent counterterms, and a running that depends on the vertex's
subtraction separately. The case is spared that by the gauge symmetry, exactly as the parent is.

## What Is Absent

**No quadratic divergence.** The scalar's mass counterterm absorbs a quadratic divergence, and its absence means
the case has no quadratic divergence to absorb. That is the technical content of "no hierarchy problem": there
is no scalar mass to be sensitive to a heavy scale.

**No vacuum-energy fine-tuning.** The case's vacuum energy is the gauge and fermion zero-point sum, and its
subtraction is the standard one. There is no scalar potential's constant to tune against.

**No scalar's scheme dependence.** The scalar's mass and quartic run with their own anomalous dimensions; the
case has none. Its only running parameters are $g_{4}$ and $\zeta$.

## The Subtraction

**The scheme.** $\overline{\mathrm{MS}}$, the parent's: the $1/\epsilon$ pole is subtracted along with the
constant that dimensional regularisation attaches to it. The choice is a convention and drops out of the
one-loop coefficient, which is scheme-independent.

**What the subtraction produces.** Finite $Z$'s, hence a finite coupling at the scale $\mu$, hence the running of
*What the Coefficient Is For*. The residue of the pole is the coefficient $b_{0}$, and the article states the
subtraction once and does not evaluate the integrals.

**What the subtraction is not.** It is not a physical statement about the theory's short distances: it is a
choice of how to split a divergent integral into a parameter and a finite part. The case's physics is in the
residue and not in the scheme.

## What the Article Does Not Do

It does not evaluate the loop integrals, which is *The One-Loop Coefficient*'s. It does not derive the Ward
identity, which is *The Gauge Identity, the Anomaly and the Axioms*'s. It does not discuss the lattice as an
alternative regulator, which is *The Particular Cases*'s. And it does not state the two-loop counterterms, which
the corpus does not compute.

## Checks

1. Dimensional regularisation; three loop sectors: connection, ghost, fermion.
2. Five counterterms: $Z_{3}$, $Z_{2}$, $Z_{1}$, $Z_{g}$, $Z_{\zeta}$.
3. No $Z_{\Xi}$, $Z_{\imath}$, $Z_{\lambda}$, $Z_{y}$; no scalar counterterm of any kind.
4. The fermion self-energy and the fermion–gauge vertex are the new divergences.
5. The gauge vacuum polarisation and the ghost self-energy are the parent's.
6. $Z_{1}=Z_{2}$ by the Ward identity; $Z_{g}$ is not independent.
7. No quadratic divergence, hence no hierarchy problem to state.
8. $\overline{\mathrm{MS}}$; the one-loop coefficient is scheme-independent.

## Summary

The case is regulated by dimensional regularisation over three strata — connection, ghost and fermion — and
subtracted with five counterterms: the gauge wave function, the fermion wave function, the vertex, the coupling
and the gauge parameter. The scalar's four counterterms are absent with the scalar, and with them the quadratic
divergence that would have made a hierarchy problem. The fermion self-energy and the fermion–gauge vertex are the
case's new divergences relative to pure Yang–Mills; the Ward identity ties them, so one residue — $b_{0}$ —
controls the running, and the scheme is $\overline{\mathrm{MS}}$ as in the parent.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $d=4-2\epsilon$ | the continued dimension |
| $Z_{3},Z_{2},Z_{1}$ | gauge, fermion and vertex renormalisation |
| $Z_{g}=Z_{1}/(Z_{2}Z_{3}^{1/2})$ | the coupling's counterterm |
| $Z_{\zeta}$ | the gauge parameter's |
| $Z_{\Xi},Z_{\imath},Z_{\lambda},Z_{y}$ | the scalar's, absent |

## Further Reading

- [The Beta Function as the Residue of a Counterterm: Scheme Dependence and the Running Coupling](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). What the residue is.
- [Scheme Dependence as a Field Redefinition: Which Running Couplings Survive a Change of Regulator](scheme-dependence-as-a-field-redefinition-which-running-couplings-survive.html). Why the one-loop coefficient is scheme-independent.
- [The Machinery Under the Primordial Action: The Trace, the Curvature, the Ghosts and the One-Loop Determinant](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html). The integrals' structure.
- [The Regulator and the Subtraction of QCD: The Lattice, the Slavnov–Taylor Identity, and the Gribov Question](the-regulator-and-the-subtraction-of-qcd-the-lattice-the-slavnov-taylor-identity-and-the-gribov-question.html). The same subtraction in QCD.
- [The One-Loop Coefficient of the No-Scalar Case: $b_{0}=12$, the Scalar's Missing $-2/3$, and the Content Meter](the-one-loop-coefficient-of-the-no-scalar-case.html). The value the residue takes.
