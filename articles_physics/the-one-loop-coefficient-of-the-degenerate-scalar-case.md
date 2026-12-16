# __The One-Loop Coefficient of the Degenerate-Scalar Case: The Parent's $b_{0}$ and the Two Mass Anomalous Dimensions__

----> <a
href="../articles_physics_simplified/the-one-loop-coefficient-of-the-degenerate-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What are the one-loop coefficients of the case, and which of them are inherited?

**The answer.** The gauge coefficient is the parent's exactly, $b_{0}=34/3$, because the deletion changes no
representation and no multiplicity. The quartic $\beta$ functions are the parent's at one loop, for the same
reason. What is new is the mass sector: two mass coefficients, $\mu_{\Xi}$ and $\mu_{s}$, that mix, so the
case's
quantitative statement is the running of the ratio $\mu_{s}/\mu_{\Xi}$ and not the running of either mass alone.

**Why the gauge coefficient cannot move.** $b_{0}$ counts the gauge sector's own contribution, the fermion
representation's index and the scalar representation's index. The deletion changes none of the three: the
fifteen connections are the fifteen, the eight Weyl fields are the eight, and the scalar is still sixteen real
components in $\mathbf{15}\oplus\mathbf{1}$. A coefficient that counts representations is blind to a coefficient
that multiplies a monomial.

**The scope and the position.** Above $M_{\mathrm{VR}}$, one loop. Twelfth article of *Biquaternion Universe
Primordial Model Degenerate-Scalar*. It cites the parent's coupling article and the renormalisation-group
article, states the inherited coefficients, and states the mixing structure of the mass sector that *The
Effective Theory* computes.

## The Gauge Coefficient

**The formula.** In the parent's convention,

$$
b_{0}=\frac{11}{3}C_{A}-\frac{4}{3}T_{R}N_{f}-\frac16T_{S},
$$

with $C_{A}=4$ for $\mathrm{SU}(4)$, $T_{R}=\tfrac12$, $N_{f}=4$ **Dirac** and the scalar's total index
$T_{S}=4$ for the $\mathbf{15}\oplus\mathbf{1}$ counted as real.

**The arithmetic, printed so it can be audited.**

$$
\frac{11}{3}\cdot4-\frac{4}{3}\cdot\frac12\cdot4-\frac16\cdot4
=\frac{44}{3}-\frac83-\frac23
=\frac{34}{3}.
$$

**Why the case's number is the same number.** Each term counts a representation: the adjoint for the gauge
fields, the fundamental per Dirac fermion, and the scalar's index. The deletion removed a quadratic monomial and
no representation, so all three counts are the parent's and the sum is the parent's.

**What the coefficient does.** $\alpha_{4}$ falls with the scale, nine e-folds of perturbative coupling with no
confinement, as in the parent. The case inherits the statement without qualification, and the reason is worth
keeping: the statement is about the gauge sector, and the case did not touch the gauge sector.

## The Quartic Coefficients

**The four $\beta$ functions.** At one loop they are the parent's, because their divergent contributions come
from the quartic vertices themselves and from the gauge and Yukawa sectors. The deletion removed no quartic
vertex and changed no gauge or Yukawa coupling, so the four functions are unchanged.

**What is *not* claimed.** The article does not claim that the quartic couplings are unchanged as functions of
the scale in the parent's *trajectory*: the trajectory depends on the mass ratios, and the case's mass ratio
differs. What is claimed is that the $\beta$ functions at one loop are the same functions of the couplings,
evaluated on the case's trajectory.

**The order.** One loop. The two-loop terms are not computed, and no statement in the category depends on them.

## The Mass Sector

**Two coefficients and a mixing.** The scalar mass sector has two coefficients, $\mu_{\Xi}$ on
$\operatorname{tr}\Xi^{2}$ and $\mu_{s}$ on $(\operatorname{tr}\Xi)^{2}$. Both are dimension-two operators with
the same quantum numbers, so the renormalisation mixes them:

$$
\mu_{\Xi}\to Z_{\Xi\Xi}\mu_{\Xi}+Z_{\Xi s}\mu_{s},
\qquad
\mu_{s}\to Z_{s\Xi}\mu_{\Xi}+Z_{ss}\mu_{s}.
$$

**What the mixing means.** A coefficient is multiplicatively renormalised when its counterterm is proportional
to itself. $\mu_{\Xi}$ is not, and $\mu_{s}$ is not: each has a counterterm proportional to the other. The
consequence is that "$\mu_{s}=0$ at one scale" does not imply "$\mu_{s}=0$ at another", even with no tuning of
$\mu_{s}$ itself — the other coefficient feeds it.

**The one-loop structure of $Z_{s\Xi}$.** The counterterm for $\mu_{s}$ receives a contribution proportional to
$\mu_{\Xi}$ from the scalar tadpole, with quartic coefficient $\lambda_{1}+10\lambda_{3}+12\lambda_{4}$, plus
the parent's gauge and Yukawa contributions, which are also proportional to $\mu_{\Xi}$ because $\mu_{\Xi}$ is
the only mass available at $\Xi=0$. Hence

$$
\beta_{\imath_{s}}=\gamma_{ss}\,\mu_{s}+\mu_{\Xi}\Bigl[c_{\lambda}\bigl(\lambda_{1}+10\lambda_{3}+12\lambda_{4}\bigr)
+c_{g}g_{4}^{2}+c_{y}y^{2}+c_{y'}y'^{2}\Bigr],
$$

with the $c$'s the parent's constants (the scalar one is $1/16\pi^{2}$ times the logarithm's coefficient, and
the
others are cited, not recomputed).

**Consequences, stated plainly.**

- $\mu_{s}=0$ is not a fixed line of the flow in the full model, because the bracket need not vanish.
- The quartic slice of the bracket vanishes on $\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$, which is one
  tuning: it is the same surface on which the one-loop quartic split vanishes, as it must be, since the
  counterterm and the split are one coefficient up to the factor four.
- At $g_{4}=y=y'=0$ the bracket is purely quartic, and the tuning is the whole condition.

**The symmetric statement for $\mu_{\Xi}$.** By the same argument, $\mu_{\Xi}$ receives a counterterm
proportional to $\mu_{s}$ whenever $\mu_{s}\neq0$, so the massless-traceless leaf's $\mu_{\Xi}=0$ is not a fixed
line either. The article states both, because a reader who protects one and not the other has used the mixing
asymmetrically.

## The Ratio

**Why the ratio is the right object.** The phase's dimensionless scalar number is
$\mu_{s}/\mu_{\Xi}$. It is the deformation parameter of *The Solutions*, and it is the quantity whose running
the
case can state without ambiguity: the individual masses run with the scale, and their ratio runs with a
logarithm that carries the physics.

**The inhomogeneous flow.** Differentiating,

$$
\frac{d}{d\ln\mu}\Bigl(\frac{\mu_{s}}{\mu_{\Xi}}\Bigr)
=\frac{\beta_{\imath_{s}}}{\mu_{\Xi}}-\frac{\mu_{s}}{\mu_{\Xi}}\frac{\beta_{\imath_{\Xi}}}{\mu_{\Xi}}
=\bigl(\gamma_{ss}-\gamma_{\Xi\Xi}\bigr)\frac{\mu_{s}}{\mu_{\Xi}}
+\Bigl[c_{\lambda}\bigl(\lambda_{1}+10\lambda_{3}+12\lambda_{4}\bigr)+c_{g}g_{4}^{2}+c_{y}y^{2}+c_{y'}y'^{2}\Bigr].
$$

So the ratio is not multiplicatively renormalised: it has a constant term. Starting at zero at
$M_{\mathrm{VR}}$, it moves away from zero at a rate set by the bracket, and the case's answer to "is the
accidental $\mathrm{O}(16)$ a line or a point" is "a point, unless the bracket vanishes".

**What the ratio is not.** It is not a coupling, and it is not a mass. It is a ratio of two coefficients of the
potential, and its logarithm is what a matching at $M_{\mathrm{VR}}$ would determine. The article keeps the
running coefficient and the mass apart: a running coefficient is not a mass, and the mass is the curvature at
$\Xi=0$.

## The Yukawa Sector

**The running is the parent's.** The two couplings $y$ and $y'$ run as in the parent at one loop, because no
Yukawa row moved and no representation moved. The three real numbers after the axial rotation are the parent's
and run the parent's way.

**Why it is cited and not repeated.** The Yukawa $\beta$ functions are a property of the fermion
representation and the scalar's, and neither changed. A reader who wants the equations is referred to the
parent's Yukawa article; the case's only interest in them is the entry they make in $\beta_{\imath_{s}}$.

## The Scalar Term, Counted Two Ways

**The per-field weight.** For a real scalar in a representation $R$, the one-loop coefficient receives
$-\tfrac16 T_{R}$ per real component, with $T_{R}$ the index of the representation. The scalar here is one
real adjoint plus one real singlet, so $T=4$ for the adjoint and $T=0$ for the singlet, and the contribution
is $-\tfrac16\cdot4=-\tfrac23$.

**The wrong count.** Counting the fifteen components as fifteen adjoint fields gives
$15\cdot\tfrac16\cdot4=10$ and $b_{0}=44/3-8/3-10=2$. The mistake is the weight: $T_{R}$ is per *field* and
not per component, and a field in the adjoint contributes one $T_{R}$ whether it has fifteen components or
five.

**Why the case makes the mistake tempting.** With sixteen degenerate masses the components look like sixteen
independent fields, and the temptation is to weight each of them. The gauge coefficient is insensitive to the
mass spectrum and to the degeneracy: it counts representations, and the representation is the adjoint plus the
singlet at every $\mu_{s}$.

**The check.** The same arithmetic in the parent gives $34/3$, and the case's $b_{0}$ equals it because the
deletion removes a mass parameter and not a field. A coefficient that changed when a mass was set to zero
would be a coefficient that depends on a parameter, which a one-loop gauge beta function does not.

## The Two Anomalous Dimensions, and the Shape of the Matrix

**The matrix.** The mass parameters $\mu_{\Xi}$ and $\mu_{s}$ mix under the renormalisation group, so their
flow is a $2\times2$ matrix acting on the pair:

$$
\frac{\mathrm d}{\mathrm d\ln\mu}
\begin{pmatrix}\mu_{\Xi}\\ \mu_{s}\end{pmatrix}
=\frac{1}{16\pi^{2}}
\begin{pmatrix}a&b\\ c&d\end{pmatrix}
\begin{pmatrix}\mu_{\Xi}\\ \mu_{s}\end{pmatrix},
$$

with $a,b,c,d$ polynomials in the quartics, the gauge coupling and the Yukawas.

**The entries that matter.** The deformation's flow is $\dot\mu_{s}=c\,\mu_{\Xi}+d\,\mu_{s}$, and the ratio's
flow is $\dot(\mu_{s}/\mu_{\Xi})=(c+(d-a)\mu_{s}/\mu_{\Xi})/16\pi^{2}+\cdots$. So the entry $c$ is the one
that creates a deformation where there was none, and its vanishing is the naturalness condition. In the scalar
sector $c\propto\lambda_{1}+10\lambda_{3}+12\lambda_{4}$.

**The triangular point.** At $\mu_{s}=0$ the matrix's lower-left entry is the only one that can move the pair
off the axis, and the flow of $\mu_{\Xi}$ is $a\mu_{\Xi}/16\pi^{2}$ alone. So the case's mass runs with its
own anomalous dimension and the deformation is created at a rate proportional to the mass — the dimensional
statement of *What the Coefficient Is For*.

**What the matrix does not say.** It does not say whether $b$ vanishes, and it does not say whether the
eigenvalues are the physical masses' anomalous dimensions. Both are two-loop or scheme questions, and the
article states the one-loop entries that its claims need and no more.

## What the Article Does Not Do

It does not compute the two-loop coefficients. It does not solve the flow; the one-loop solution is a
logarithm, and the ratio's flow is quoted as a rate. It does not treat the matching at $M_{\mathrm{VR}}$,
which sets the boundary value. It does not claim that $b_{0}$'s equality with the parent's is an accident: it
is the statement that the deletion removes no field, and the article says so twice because it is the section's
whole content.

## Checks

1. $b_{0}=34/3$, with the arithmetic $44/3-8/3-2/3$ printed.
2. No representation and no multiplicity moved, so the gauge coefficient is inherited exactly.
3. The four quartic $\beta$ functions are the parent's at one loop.
4. The mass sector mixes: each mass has a counterterm proportional to the other.
5. $\beta_{\imath_{s}}$ has a quartic part $\propto\lambda_{1}+10\lambda_{3}+12\lambda_{4}$ plus gauge and Yukawa
   parts, all proportional to $\mu_{\Xi}$.
6. The ratio $\mu_{s}/\mu_{\Xi}$ has an inhomogeneous flow; $\mu_{s}=0$ is not a fixed line.
7. No two-loop coefficient is claimed.

## Summary

The gauge coefficient is the parent's, $b_{0}=34/3$, and the four quartic $\beta$ functions are the parent's at
one loop, because neither count reads a mass. The case's own content is the mass sector: two dimension-two
coefficients with the same quantum numbers mix, so neither is multiplicatively renormalised, and the vanishing
of either at one scale does not survive to another. The quantitative statement is the flow of the ratio
$\mu_{s}/\mu_{\Xi}$: it has an inhomogeneous term whose quartic part is
$\lambda_{1}+10\lambda_{3}+12\lambda_{4}$, whose gauge part is nonzero for $g_{4}\neq0$, and whose vanishing is
a tuning rather than a symmetry.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $b_{0}=34/3$ | the gauge coefficient, $C_{A}=4$, $N_{f}=4$ Dirac, $T_{S}=4$ |
| $Z_{ij}$ | the mass renormalisation matrix, $i,j\in\{\Xi,s\}$ |
| $\gamma_{ss}$, $\gamma_{\Xi\Xi}$ | the diagonal anomalous dimensions |
| $\mu_{s}/\mu_{\Xi}$ | the deformation parameter whose running the article states |
| $c_{\lambda},c_{g},c_{y},c_{y'}$ | the coefficients of the mixing, cited from the parent |

## Further Reading

- [The Primordial Coupling](the-primordial-coupling.html). $b_{0}=34/3$, asymptotic freedom and $\alpha_{4}$.
- [The Yukawa Block Above $M_{\mathrm{VR}}$](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html). Two structures and three numbers.
- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html). The flow equations.
- [The Effective Theory of the Degenerate-Scalar Case](the-effective-theory-of-the-degenerate-scalar-case.html). What the mixing does to the spectrum.
