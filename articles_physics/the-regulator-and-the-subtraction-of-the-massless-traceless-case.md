# __The Regulator and the Subtraction of the Massless-Traceless Case: The Missing Mass Counterterm and the Infrared Regulator__

----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The divergences have to be regulated and subtracted. What does $\mu_{\Xi}=0$ change in the
ultraviolet roster, and what new obligation does a massless fifteen create in the infrared?

**The answer.**

$$
\boxed{\;\text{the ultraviolet roster loses one entry and gains none: }\mu_{\Xi}\text{ renormalises multiplicatively, so zero stays zero; and the infrared needs a regulator the parent never needed, because fifteen modes have no mass.}\;}
$$

**The three statements.** First, the scheme is the parent's and the counterterm list is the parent's minus
$\delta\mu_{\Xi}$. Second, no new counterterm appears in its place: a mass term is renormalised
multiplicatively, $\beta_{\mu_{\Xi}}\propto\mu_{\Xi}$, so a vanishing mass parameter is a fixed point of the
renormalisation group and the deletion is radiatively stable. Third, the infrared is new: fifteen massless
scalars make every loop integral at zero external momentum infrared-divergent, and the case must state how that
divergence is regulated and why the answer does not depend on the regulator.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, in minimal subtraction. The parent's worked
subtraction is cited, not repeated.

**Position.** The regulator stage of *Biquaternion Universe Primordial Model Massless-Traceless*. A connector
with two structural remarks: the missing counterterm and the new infrared.

## The Ultraviolet

**The scheme.** Dimensional regularisation, $d=4-2\epsilon$, minimal subtraction, as the parent uses it. The
divergences are poles in $\epsilon$, the counterterms are the poles, and no scheme refers to the value of a
scalar mass.

**The counterterm roster.** The parent's list is: the gauge coupling and the wave functions of the three
carriers, the two scalar masses, the four quartics, the two Yukawa structures, the gauge parameter and the
angle. At $\mu_{\Xi}=0$ the list loses $\delta\mu_{\Xi}$ and loses nothing else. In particular no counterterm is
added for a structure that the case does not have, and none is added for the trace's mass, which is still
present.

**The one number that is checked.** The one-loop coefficient of the gauge coupling is computed from the content,
and the content did not move: fifteen connections, eight Weyl fields, one Hermitian $16$-component scalar. So

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac{1}{6}T_Sn_s
=\frac{44}{3}-\frac{8}{3}-\frac{2}{3}=\frac{34}{3},
$$

with $C_A=4$, $T_RN_f=\tfrac12\times4=2$ and $T_Sn_s=4$ in the parent's convention for the sixteen-component
Hermitian multiplet. A deletion in the scalar potential cannot change this number, and the arithmetic shows why:
the three terms count fields, and no field was removed.

## Why Zero Stays Zero

**The statement.** The mass parameter's beta function is proportional to the mass parameter,

$$
\mu\frac{d\mu_{\Xi}}{d\mu}=\gamma_{\Xi}\,\mu_{\Xi}+\dots,
$$

because a mass term is the only structure of its dimension and its renormalisation is multiplicative. So
$\mu_{\Xi}=0$ is preserved by the renormalisation group: the case is a fixed line, not a tuning.

**Why this is worth a section.** A reader may expect the loop to generate a mass for a massless scalar, by
analogy with a quadratically divergent self-energy. The expectation is half right and the half that is wrong
matters. The self-energy at zero momentum does contain a quadratic divergence; but the counterterm that removes
it is proportional to $\mu_{\Xi}$, so at $\mu_{\Xi}=0$ the divergence is subtracted by a counterterm the case
does not have and the renormalised mass stays zero. No symmetry protects the mass; the multiplicative structure
of the renormalisation does, and that is enough at one loop and at every loop.

**The distinction the case must keep.** The mass that the case generates is not this one. It is the curvature
of the effective potential at its minimum, a property of the *vacuum*, not a term in the action. The two are
computed from different objects — a self-energy at the origin and a second derivative at the minimum — and the
first is zero while the second is not.

## The Infrared

**Why the parent did not need this section.** In the parent every scalar has a mass, $\mu_{\Xi}$ on the fifteen
and $\mu_{\Xi}+4\mu_{s}$ on the trace, so every loop integral has an infrared cutoff at the lightest mass and the
integrals converge at zero momentum. In the case fifteen masses are zero, so the integrals at zero momentum
diverge logarithmically and the divergence is physical: it is the statement that the phase has no scale.

**The regulator.** Two devices, and they agree:

- **The fictitious mass.** Give each of the fifteen a mass $\epsilon$, compute, and check that the
  $\epsilon$-dependence cancels in every renormalised quantity. This is the standard device and it is legitimate
  as long as the quantity computed is infrared-safe.
- **Differentiation in the background.** Compute the potential's derivatives with respect to $\phi$ rather than
  the potential itself. Each derivative lowers the degree of infrared sensitivity by one power of the
  propagator, and the direction-dependent coefficient $A(\mathsf U_{\mathrm{dir}})$ — a sum of mass-squared eigenvalues squared —
  is finite in the infrared because it is a difference of logarithms at fixed $\phi$.

**The statement the case needs.** The object the case computes is not the potential's absolute value, which is
infrared-divergent and scheme-dependent, but its *shape*: the coefficient of $\ln(\phi^{2}/\mu^{2})$ and the
finite part beside it. Both are infrared-finite, and neither depends on which of the two devices is used.

**What the infrared does to the subtraction.** Nothing in the ultraviolet roster. The infrared divergence is
not a pole in $\epsilon$ and is not subtracted: it cancels between the tree and the loop in every physical
quantity, by the standard argument that a massless theory's infrared divergences exponentiate and cancel in
infrared-safe observables.

## The Finite Part

**The form.** In the background $\Xi=\phi\mathsf U_{\mathrm{dir}}$ the one-loop potential's logarithm has a coefficient and a
constant,

$$
V_{\text{one loop}}=\phi^{4}\Bigl[A(\mathsf U_{\mathrm{dir}})\ln\frac{\phi^{2}}{\mu^{2}}+B(\mathsf U_{\mathrm{dir}})\Bigr],
\qquad
B(\mathsf U_{\mathrm{dir}})=\frac{1}{64\pi^{2}}\sum_{\imath n_ik_i^{2}\bigl(\ln k_i-c_i\bigr),
$$

where $k_i$ are the mass-squared eigenvalues in units of $\phi^{2}$ and $c_i$ are the scheme's constants
($\tfrac32$ for scalars and fermions, $\tfrac56$ for connections). The two functions are the case's central
objects, and §*The Effective Theory* states them; the regulator's job is to say that both are scheme-finite and
that their difference across directions is regulator-independent.

**What is not subtracted.** The finite part is not removed by a counterterm. It is the physical content of the
one-loop potential, and a scheme that removed it would be a scheme that removed the phenomenon.

## The Divergences, Enumerated

**What can diverge.** At one loop the divergences of the case's action are of three kinds and there are exactly
five of them, one per structure that the counterterm list allows:

| divergence | counterterm | does the case have it? |
| --- | --- | --- |
| $\Lambda^{4}$ | vacuum energy | yes, and it is subtracted |
| $\Lambda^{2}$ | $\mu_{\Xi}\operatorname{tr}\Xi^{2}$ | **no** — the row is absent |
| $\Lambda^{2}$ | $\mu_{s}(\operatorname{tr}\Xi)^{2}$ | yes, it is row $5$ |
| $\ln\Lambda$ | $F^{2}$, $\bar\xi iD\xi$, $(\partial\Xi)^{2}$ | yes, the wave-function renormalisations |
| $\ln\Lambda$ | the five quartics | yes, the running |

**The line that matters.** The second row is the case's whole ultraviolet statement: a quadratically divergent
mass for the fifteen would require a counterterm that the action does not contain, and in dimensional
regularisation it is not generated either — the fifteen's self-energy at one loop is proportional to $p^{2}$ for
massless internal lines, so its divergence is a wave-function and not a mass. So the deletion is consistent at
one loop: what is absent at tree level is not regenerated by the loop's divergences. That is the precise sense
of "$\mu_{\Xi}$ renormalises multiplicatively, so zero stays zero".

**Where the argument is fragile.** In a cutoff scheme the second row *is* generated, because
$\int^{\Lambda}d^{4}k/k^{2}\sim\Lambda^{2}$ is nonzero and multiplies $\operatorname{tr}\Xi^{2}$. The case's
stability statement is therefore a statement in a mass-independent scheme, and a reader who regulates with a
hard cutoff will find a quadratic sensitivity to the cutoff that has to be fine-tuned away. The article says
which scheme it uses and why: dim reg, because the case's claim is about the *structure* of the counterterms and
not about their size.

## The Infrared Regulator and the Order of Limits

**Why the infrared needs a regulator.** Fifteen massless modes give every loop an infrared region where the
internal momentum can vanish, and the integrals diverge there for the same reason they diverge in QED with a
massless fermion. The parent had no such region: its fifteen were massive and the infrared was cut off at
$\mu_{\Xi}$.

**The two devices.** Either give the fifteen a small mass $\epsilon^{2}$ and take $\epsilon\to0$ at the end, or
use dimensional regularisation in the infrared as well and read the divergences as $1/\epsilon_{\text{IR}}$
poles. The two agree on the divergent parts — that is the standard theorem — and differ in the finite parts by a
logarithm of the ratio of the two regulators. So a case's finite part $B$ is only defined together with the
statement of which device was used, which is why the effective-theory article treats $B$ as scheme-dependent and
$A$ as not.

**The order of limits.** The case has three scales — the ultraviolet cutoff, the renormalisation scale $\mu$, and
the infrared regulator $\epsilon$ — and the limits do not commute. Taking $\epsilon\to0$ before $\mu$ is fixed
gives logarithms of $\epsilon/\mu$; taking $\mu$ to the infrared first gives logarithms of $\phi/\epsilon$. The
physical statement is the one in which the infrared regulator is replaced by the loop-generated mass
$h_{i}\phi_{*}^{2}$, because that is what actually cuts the region off in the broken phase; the article states
the regulated result and the replacement, and it does not pretend the two are the same computation.

## What the Regulator Does Not Do

It does not choose a direction: the coefficient $A(\mathsf U_{\mathrm{dir}})$ depends on the direction and no subtraction removes
that dependence. It does not fix a scale: $\mu$ is a scheme scale and the physical scale is generated
exponentially. And it does not change $b_0$: the coefficient is a count of fields, and the count is the
parent's.

## Checks

1. The scheme is dimensional regularisation with minimal subtraction, as the parent's.
2. The counterterm roster loses $\delta\mu_{\Xi}$ and gains nothing.
3. $\beta_{\mu_{\Xi}}\propto\mu_{\Xi}$, so $\mu_{\Xi}=0$ is radiatively stable.
4. $b_0=\tfrac{44}{3}-\tfrac{8}{3}-\tfrac23=\tfrac{34}{3}$ from the unchanged content.
5. The infrared needs a regulator because fifteen masses are zero; the fictitious mass and the
   differentiation-in-$\phi$ devices agree.
6. $A(\mathsf U_{\mathrm{dir}})$ and $B(\mathsf U_{\mathrm{dir}})$ are infrared-finite; the absolute value of $V$ is not.
7. No counterterm removes the finite part or the direction dependence.

## Summary

The case's ultraviolet is the parent's minus one counterterm, and the minus is stable: a mass parameter
renormalises multiplicatively, so zero stays zero and no loop generates a term in the action. The case's
infrared is new, because fifteen modes have no mass, and it is handled by a fictitious mass or by
differentiating in the background, with the same answer. What the regulator delivers is a coefficient
$A(\mathsf U_{\mathrm{dir}})$ and a finite part $B(\mathsf U_{\mathrm{dir}})$ that are infrared-finite, scheme-finite and direction-dependent — the
two objects the effective theory is built from.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\epsilon$ | $4-d$ in $d=4-2\epsilon$ |
| $\delta\mu_{\Xi}$ | the counterterm the case does not have |
| $k_i$ | mass-squared eigenvalues in units of $\phi^{2}$ |
| $c_i$ | $\tfrac32$ (scalars, fermions), $\tfrac56$ (connections) |
| $A(\mathsf U_{\mathrm{dir}})$, $B(\mathsf U_{\mathrm{dir}})$ | the logarithm's coefficient and the finite part |

## Further Reading

- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html). The parent's scheme.
- [The Primordial Coupling](the-primordial-coupling.html). The $b_0$ arithmetic in full.
- [The Effective Theory of the Massless-Traceless Case](the-effective-theory-of-the-massless-traceless-case.html). $A$ and $B$ at work.
