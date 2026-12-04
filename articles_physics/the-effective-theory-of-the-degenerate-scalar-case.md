# __The Effective Theory of the Degenerate-Scalar Case: The One-Loop Lifting of the Sixteen and the Trace Mass It Generates__

----> <a
href="../articles_physics_simplified/the-effective-theory-of-the-degenerate-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Does the accidental $\mathrm{O}(16)$ of the quadratic form survive the loop?

**The answer.** No, not untuned. The one-loop mass matrix at $\Xi=0$ has a part proportional to the identity and
a part proportional to the trace projector, and the second is nonzero for generic quartics. Its scalar piece is

$$
B_{\lambda}=\frac{\mu_{\Xi}}{4\pi^{2}}\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)
\bigl(\lambda_{1}+10\lambda_{3}+12\lambda_{4}\bigr),
$$

which is the mass split and, divided by $\operatorname{tr}\mathbb 1=4$, the generated trace mass

$$
\mu_{s}^{\lambda}=\frac{\mu_{\Xi}}{16\pi^{2}}\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)
\bigl(\lambda_{1}+10\lambda_{3}+12\lambda_{4}\bigr).
$$

The gauge sector adds a split of its own, nonzero whenever $g_{4}\neq0$, because the $\mathbf{15}$ carries
$C_{2}=4$ and the singlet carries $C_{2}=0$. So the $\mathbf{15}\oplus\mathbf{1}$ split is not merely a
deformation one may set to zero: it is regenerated at one loop by the same $\mathrm{U}(4)$ that made the
deformation possible, and the trace term's $4\mu_{s}$ is bought back with a logarithm.

**Why this is the category's central article.** Every other article states an inheritance or a count. This one
computes something the parent does not contain: the curvature of the one-loop effective potential at the
symmetric point, in the direction that the deletion set to zero. It is the only article in the category whose
result is not the parent's.

**The scope and the position.** Above $M_{\mathrm{VR}}$, one loop, at $\Xi=0$. Fourteenth article of
*Biquaternion Universe Primordial Model Degenerate-Scalar*. It cites the parent's effective action, the
identity-background computation and the broken-vacuum computation, and it reuses none of their numbers.

## What Is Computed and What Is Not

**No flat direction, so no Coleman–Weinberg potential.** The case's classical potential has a single minimum at
$\Xi=0$, and the minimum is not degenerate. There is no direction along which the tree potential is flat, so
there is no comparison of $V_{1}$ at two vacua to make and no question of a radiatively generated vacuum. The
object that carries the physics is the second derivative of $V_{1}$ at the origin.

**The mass matrix.** Write the scalar Hessian as

$$
M^{2}=\mu_{\Xi}\mathbb 1_{16}+\delta M^{2},
$$

with $\delta M^{2}$ the one-loop correction. The two invariants of $M^{2}$ under $\mathrm{U}(4)$ are the common
mass and the trace-versus-traceless splitting, and the article states both: the first is a shift of
$\mu_{\Xi}$, the second is a generated $\mu_{s}$.

**Three computations that look alike, kept apart.**

- The existing identity-background coefficient $0.0570\lambda_{1}^{2}$ is a $\rho^{4}\ln\rho^{2}$ number at a
  nonzero background $\Xi=\rho\mathbb 1$. It is the curvature of $V_{1}$ along the radial direction, and it is
  not the mass matrix at the origin.
- The broken-vacuum computation uses $\mu_{\Xi}=(14\lambda_{1}+24\lambda_{2})v^{2}$ at the $D$-vacuum below
  $M_{\mathrm{VR}}$. It is a different background and a different phase.
- This article has $\mu_{\Xi}\neq0$, $\mu_{s}=0$ and no background. It cites the first two and reuses neither.

**Why the distinction is not pedantic.** A reader who takes the $0.0570\lambda_{1}^{2}$ coefficient as "the
case's one-loop result" has computed the potential's shape at large amplitude and not the fate of the
degeneracy at the origin. The two answers differ in sign structure and in what they are a function of.

## The One Diagram

**Why there is only one.** The potential has no cubic term: every scalar self-coupling is quartic. So the
one-loop two-point function at zero external momentum has exactly one diagram — a single quartic vertex with two
legs external and two closed into the loop. There is no triangle, no bubble with two cubic vertices, and no
tadpole with an external leg, because there is no cubic vertex and no scalar expectation value.

**The formula.** With $V_{abcc}=\partial_{a}\partial_{b}\partial_{c}\partial_{c}V$ evaluated at $\Xi=0$ and
summed over $c$,

$$
\delta M^{2}_{ab}=\frac{\mu_{\Xi}}{32\pi^{2}}
\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)V_{abcc}.
$$

**Where the coefficient comes from.** For one real mode of mass $m^{2}$,
$V_{1}=\frac{1}{64\pi^{2}}m^{4}(\ln\frac{m^{2}}{\mu^{2}}-\frac32)$, and its derivative with respect to $m^{2}$
is
$\frac{m^{2}}{32\pi^{2}}(\ln\frac{m^{2}}{\mu^{2}}-1)$. Evaluating at $m^{2}=\mu_{\Xi}$ and multiplying by the
second derivative of the mass with respect to the background gives the formula. Both the $1/64\pi^{2}$ and the
$-1$ are visible in it.

**Why the quadratic part does not enter $V_{abcc}$.** The quadratic term $\mu_{\Xi}\operatorname{tr}\Xi^{2}$
contributes a constant to the Laplacian $\partial_{c}\partial_{c}V$ and therefore nothing to its second
derivative. Only the quartic part enters the tensor, and that is why the correction is proportional to the
quartics and not to $\mu_{\Xi}^{2}$.

## The Tensor $V_{abcc}$

**The basis.** Sixteen Hermitian generators $T_{a}$ with $\operatorname{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$:
the fifteen traceless ones and the trace generator $T_{\mathrm{tr}}=\mathbb 1/(2\sqrt2)$. The scalar is
$\Xi=\sum_{a}x_{a}T_{a}$, and the $x_{a}$ are canonical.

**The result.**

$$
V_{abcc}
=\bigl(16\lambda_{1}+36\lambda_{2}+4\lambda_{3}\bigr)\delta_{ab}
+\bigl(8\lambda_{1}+80\lambda_{3}+96\lambda_{4}\bigr)P_{ab},
\qquad
P_{ab}=\delta_{a,\mathrm{tr}}\delta_{b,\mathrm{tr}}.
$$

**The two checks.** The tensor was computed twice, by a symbolic Laplacian of the quartic and by a finite
difference Laplacian with random couplings, and the two agree. The same basis reproduces the corpus's
identity-background Hessian — fifteen at $\tfrac32\lambda_{1}+2\lambda_{2}$ and one at
$\tfrac32\lambda_{1}+6\lambda_{2}$ — which fixes the normalisation of the basis and of the tensor together.

**What the shape says before any number is read.** The tensor is block-diagonal with two values: one on the
fifteen and one on the trace. That is not an assumption; it is what $\mathrm{U}(4)$ invariance allows, and the
computation confirms it. The question "does the sixteen split" is therefore the question "are the two values
equal", and the answer is read off the two coefficients.

## What the Coefficients Say

**$\lambda_{2}$ is in the common shift only.** $\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}$ is the only
$\mathrm{O}(16)$-invariant quartic among the four, so its tadpole must be proportional to $\delta_{ab}$. That is
why the trace-projector coefficient has no $\lambda_{2}$ in it, and why the $\mathrm{O}(16)$-symmetric point
reproduces itself: at $\lambda_{1}=\lambda_{3}=\lambda_{4}=0$ the split vanishes identically.

**$\lambda_{1}$ is in both.** $\lambda_{1}\operatorname{tr}\Xi^{4}$ splits through the trace leg of the
identity: the term is not $\mathrm{O}(16)$-invariant, and its tadpole has both a common part and a trace part.
A count that put $\lambda_{1}$ only in the common shift, or only in the split, would be wrong in one of the two
coefficients.

**$\lambda_{3}$ is in both, with a large split coefficient.**
$(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$
has two trace legs, so it reaches the common shift and the split. The numbers are $4$ and $80$.

**$\lambda_{4}$ is in the split only.** $(\operatorname{tr}\Xi)^{4}$ is a function of the trace alone, so it has
no traceless projection at all: its tadpole vanishes on the fifteen and is nonzero on the trace. The numbers are
$0$ and $96$.

**The rule that must not be broken.** The split carries $\lambda_{1}$, $\lambda_{3}$ and $\lambda_{4}$, and not
$\lambda_{2}$. A derivation that reduces the split to $\lambda_{3},\lambda_{4}$ has dropped
$\lambda_{1}\operatorname{tr}\Xi^{4}$'s trace leg, and it will predict the wrong tuning surface.

## The Mass Matrix

**Assembled.** With the two other sectors cited rather than recomputed,

$$
M^{2}_{1}=\mu_{\Xi}\mathbb 1_{16}
+\frac{\mu_{\Xi}}{32\pi^{2}}\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)
\Bigl[\bigl(16\lambda_{1}+36\lambda_{2}+4\lambda_{3}\bigr)\mathbb 1_{16}
+\bigl(8\lambda_{1}+80\lambda_{3}+96\lambda_{4}\bigr)P_{\mathrm{tr}}\Bigr]
+M^{2}_{1,\mathrm{gauge}}+M^{2}_{1,\mathrm{Yuk}}.
$$

**The gauge piece splits.** It is not proportional to the identity, and it cannot be: $\mathrm{O}(16)$ acts
irreducibly on the sixteen, but $\mathrm{U}(4)$ acts as $\mathbf{15}\oplus\mathbf{1}$, so every
$\mathrm{U}(4)$-invariant correction is block-diagonal with two values and the only question is whether the
values coincide. For the gauge piece they do not: the $\mathbf{15}$ carries the adjoint Casimir
$C_{2}(\mathbf{15})=4$ and the singlet carries $C_{2}(\mathbf{1})=0$, so the gauge loop shifts the two blocks by
$4g_{4}^{2}$ times the parent's coefficient. This is nonzero whenever $g_{4}\neq0$, which the model has.

**The Yukawa piece splits too.** It is block-diagonal for the same reason, and its two values coincide only if
the coupling is proportional to the identity on the sixteen, which it is not: $y$ multiplies $\Xi_{0}$ and $y'$
multiplies $\operatorname{tr}\Xi$. So the fermion determinant weighs the two blocks differently.

**What the mass matrix is not.** It is not $\mu_{\Xi}\mathbb 1_{16}$ plus a correction proportional to
$\mathbb 1_{16}$. A note or a derivation that says so has used the irreducibility of $\mathrm{O}(16)$ and
forgotten that the model's own symmetry is $\mathrm{U}(4)$. The correct statement is block-diagonal with two
values, and the two values differ.

**What is fixed here and what is cited.** The article fixes $M^{2}_{1,\lambda}$ and its two coefficients. The
gauge and Yukawa pieces are cited from the parent's determinant computation; their structure — block-diagonal,
two values, the gauge difference proportional to $4g_{4}^{2}$ — is what the case needs from them.

## The Split and the Generated Trace Mass

**The split.** Adding the scalar piece,

$$
B_{\lambda}=\frac{\mu_{\Xi}}{4\pi^{2}}\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)
\bigl(\lambda_{1}+10\lambda_{3}+12\lambda_{4}\bigr),
$$

which is $8(\lambda_{1}+10\lambda_{3}+12\lambda_{4})$ times
$\frac{\mu_{\Xi}}{32\pi^{2}}(\ln-1)$: the factor eight is $8\lambda_{1}+80\lambda_{3}+96\lambda_{4}$ divided by
the bracket, and the factor four in the denominator is $\operatorname{tr}\mathbb 1$.

**The generated trace mass.** Dividing the split by four,

$$
\mu_{s}^{\lambda}=\frac{\mu_{\Xi}}{16\pi^{2}}\Bigl(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1\Bigr)
\bigl(\lambda_{1}+10\lambda_{3}+12\lambda_{4}\bigr),
$$

because the tree split is $4\mu_{s}$ and the loop's split is $4\mu_{s}^{\mathrm{eff}}$. This is the sense in
which the deleted row comes back: not as a row, but as a coefficient the loop writes.

**The magnitude.** With $\lambda_{i}\sim0.1$ and a logarithm of order one,
$\mu_{s}^{\lambda}/\mu_{\Xi}\sim0.1/16\pi^{2}\approx6\times10^{-4}$. The split is small and it is not zero, and
the two statements are compatible: a small nonzero split is exactly what "not radiatively natural" means.

**Why the gauge piece decides the question.** The scalar piece can be tuned away by one condition on the
quartics. The gauge piece cannot be tuned away without tuning $g_{4}$, because it is $4g_{4}^{2}$ times a
coefficient and $g_{4}\neq0$ is the model. So the honest answer to "does the accidental $\mathrm{O}(16)$ survive
the loop" is: not in the full model, and in the quartic-only slice only on a surface.

**The condition.** The total split vanishes when

$$
\lambda_{1}+10\lambda_{3}+12\lambda_{4}+\bigl(\text{gauge}\bigr)+\bigl(\text{Yukawa}\bigr)=0.
$$

The case's own slice, at $g_{4}=y=0$, is $\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$: a single tuning and not an
automatic property. At $\lambda_{3}=\lambda_{4}=0$ the slice is $\lambda_{1}=0$; at $\lambda_{1}=\lambda_{4}=0$
it is $\lambda_{3}=0$; and the $\mathrm{O}(16)$-invariant point $\lambda_{1}=\lambda_{3}=\lambda_{4}=0$ is
inside it.

**The shape of the answer.** The $\mathbf{15}\oplus\mathbf{1}$ split is not a deformation one may set to zero
and
forget. It is regenerated by the same $\mathrm{U}(4)$ that makes the deformation possible, with a logarithm, and
the trace term's $4\mu_{s}$ is bought back at one loop. That sentence is the category's result.

## The Matching

**At $M_{\mathrm{VR}}$.** The parent matches with a trace mass $\mu_{\Xi}+4\mu_{s}$. The case matches at tree
level with $\mu_{\Xi}$ and at one loop with $\mu_{\Xi}+4\mu_{s}^{\mathrm{eff}}$. The difference between the two
matchings is the deletion and its one-loop reversal, stated in one line.

**What is matched.** The gauge coupling, the quartic couplings and the Yukawa couplings at the scale
$M_{\mathrm{VR}}$, plus the two mass coefficients. The five doubling numbers of the ledger are below
$M_{\mathrm{VR}}$ and are matched as in the parent.

**What the matching does not do.** It does not set $\mu_{s}=0$ at $M_{\mathrm{VR}}$ and leave it there: the
running between $M_{\mathrm{VR}}$ and $\mu_{\Xi}$ generates a nonzero value, and the matching at $\mu_{\Xi}$ is
what the article's formula states. The case is defined by $\mu_{s}(M_{\mathrm{VR}})=0$, not by
$\mu_{s}(\mu_{\Xi})=0$.

**The one-line summary of the section.** A deletion at the matching scale is a point at that scale; whether it
is a point at the mass scale is the flow, and the flow says no.

## Validity, Scheme and the Open Check

**The validity conditions.** The quartics small, $\lambda_{i}\ll1$, and $\mu_{\Xi}$ the largest scalar scale in
the loop. Both are needed: the first for the one-loop truncation, the second so that no heavier scalar is
integrated out inside the diagram.

**The scheme.** Dimensional regularisation, with $\overline{\mathrm{MS}}$ entering only through
$\ln(\mu_{\Xi}/\mu^{2})$. The coefficient of the logarithm is scheme-independent, so the surface
$\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$ is a statement about the running quartics at $\mu_{\Xi}$ and not a
scheme artefact. The finite part is scheme-dependent, and the article does not attach a number to it.

**The open check.** The condition is on the curvature, that is on the mass matrix. Whether the $\mathrm{O}(16)$
degeneracy also survives in the pole masses requires the one-loop field-renormalisation matrix, and that matrix
must be computed and must not be assumed proportional to the identity: the same $\mathbf{15}\oplus\mathbf{1}$
argument applies to it. The article states the check and does not assume its outcome.

**What the article does not claim.** It does not claim a two-loop result, a value for $\mu_{s}^{\mathrm{eff}}$
beyond the one-loop logarithm, or a resolution of the tuning. It claims the structure of the sum, the symmetric
point, the two invariants and the vanishing surface.

## What the Article Does Not Do

It does not compute a two-loop coefficient, and it does not claim that its one-loop result is the pole-mass
splitting: the field-renormalisation matrix is the open check, and until it is computed the statement is about
the mass matrix at the origin. It does not fix a scheme beyond stating which constant is scheme-dependent. It
does not treat the gauge and Yukawa sectors' separate computations in full; their contributions are quoted as
they enter the bracket. And it does not claim that the tuning surface is preferred: it is a surface in the
quartic space at which one coefficient vanishes, and a reader who wants naturalness needs an argument this
article does not supply.

## Checks

1. The one-loop two-point function at $\Xi=0$ has one diagram, because there is no cubic vertex and no
   expectation value.
2. The coefficient is $\frac{\mu_{\Xi}}{32\pi^{2}}(\ln-1)$, the derivative of $m^{4}(\ln-\tfrac32)$ at
   $m^{2}=\mu_{\Xi}$.
3. $V_{abcc}=(16\lambda_{1}+36\lambda_{2}+4\lambda_{3})\delta_{ab}+(8\lambda_{1}+80\lambda_{3}+96\lambda_{4})P_{ab}$,
   verified twice and consistent with the identity-background Hessian.
4. $\lambda_{2}$ is in the common shift only; $\lambda_{1}$ and $\lambda_{3}$ are in both; $\lambda_{4}$ is in
   the split only.
5. The split is $B_{\lambda}=\frac{\mu_{\Xi}}{4\pi^{2}}(\ln-1)(\lambda_{1}+10\lambda_{3}+12\lambda_{4})$, and
   $\mu_{s}^{\lambda}=B_{\lambda}/4$.
6. The gauge and Yukawa pieces are block-diagonal with two unequal values; the gauge difference is
   $4g_{4}^{2}$ times the parent's coefficient.
7. The total split vanishes on one surface; the quartic slice of it is one tuning; the $\mathrm{O}(16)$ point is
   inside it.
8. The matching is at $M_{\mathrm{VR}}$, and the case is $\mu_{s}(M_{\mathrm{VR}})=0$.

## Summary

The loop lifts the sixteen. At $\Xi=0$ the only one-loop two-point diagram is the quartic tadpole, and its
tensor is block-diagonal with two values: $16\lambda_{1}+36\lambda_{2}+4\lambda_{3}$ on the common mass and
$8\lambda_{1}+80\lambda_{3}+96\lambda_{4}$ on the split. The split divided by four is a generated trace mass,
$\mu_{\Xi}(\ln-1)(\lambda_{1}+10\lambda_{3}+12\lambda_{4})/16\pi^{2}$, so the deleted row returns as a
coefficient the loop writes. The gauge sector adds a split of its own, nonzero for $g_{4}\neq0$, because
$C_{2}(\mathbf{15})=4$ and $C_{2}(\mathbf{1})=0$; the Yukawa sector adds a third. So the accidental
$\mathrm{O}(16)$ does not survive untuned, the trace term's $4\mu_{s}$ is bought back with a logarithm, and the
$\mathbf{15}\oplus\mathbf{1}$ split is a one-parameter deformation only at the matching scale. The surface on
which the quartic split vanishes is one tuning; the full surface includes the gauge and Yukawa pieces and is not
a symmetry.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $M^{2}=\mu_{\Xi}\mathbb 1_{16}+\delta M^{2}$ | the tree Hessian plus the one-loop correction |
| $V_{abcc}$ | $\partial_{a}\partial_{b}\partial_{c}\partial_{c}V$ at $\Xi=0$ |
| $T_{a}$, $T_{\mathrm{tr}}=\mathbb 1/(2\sqrt2)$ | the sixteen generators, $\operatorname{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ |
| $P_{ab}$ | the trace projector $\delta_{a,\mathrm{tr}}\delta_{b,\mathrm{tr}}$ |
| $B_{\lambda}$ | the quartic split, $4\mu_{s}^{\lambda}$ |
| $\mu_{s}^{\mathrm{eff}}$ | the generated trace mass, $B/4$ |
| $\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$ | the quartic tuning surface |
| $C_{2}(\mathbf{15})=4$, $C_{2}(\mathbf{1})=0$ | why the gauge piece splits |

## Further Reading

- [The Effective Action of the Primordial Model](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html). 1PI, the one-loop potential and the derivative expansion.
- [The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html). The background coefficient, cited not reused.
- [The Trace Direction of the Condensate Above $M_{\mathrm{VR}}$](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html). The trace direction and why the factor three is not exact.
- [The Mean-Field Action Above $M_{\mathrm{VR}}$](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html). Two invariants and the large-$N$ potential.
- [The Regulator and the Subtraction of the Degenerate-Scalar Case](the-regulator-and-the-subtraction-of-the-degenerate-scalar-case.html). The counterterm this computation requires.
