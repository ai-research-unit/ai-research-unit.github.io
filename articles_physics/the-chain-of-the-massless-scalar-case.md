# __The Chain of the Massless-Scalar Case: A Gaussian With Sixteen Zero Modes and the Determinant That Needs the Loop__

----> <a href="../articles_physics_simplified/the-chain-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The chain goes from the action to the generating functional, then to the connected functional,
then to the effective action. The first step is a Gaussian integral over the scalar. What does that step look
like when *none* of the sixteen directions has a mass?

**The answer.**

$$
\boxed{\;\text{the fluctuation operator is }-D^{2}+H(\Xi)\text{ with }H(\Xi=0)=0\text{ on all sixteen};\ \text{the free determinant is infrared-divergent; the loop is organised by the quartics.}\;}
$$

**The three statements.** First, the chain's objects — measures, sources, the fermion determinant, the ghost
determinant — are the parent's, because no field was removed. Second, the scalar fluctuation operator is
$-D^{2}+H(\Xi)$ with $H$ the Hessian of the potential, and at $\mu_{\Xi}=\mu_{s}=0$ and $\Xi=0$ that Hessian
vanishes identically on all sixteen components, so the Gaussian is the massless one on the whole scalar and its
determinant is both infrared-divergent and independent of any mass. Third, that is not a defect of the expansion
but its reorganisation: with no mass gap anywhere the loop counting is by powers of the quartics, and the
one-loop effective potential is the first term that knows about the potential's shape.

**What is sharper here than in the sibling case.** The massless-traceless case kept one massive direction, and
that single mass was enough to give the determinant a scale. Here there is none: the free determinant has no
scale in it at all, so the chain cannot even be organised by "large mass against small momentum". It is organised
by the quartics alone, and the first nontrivial term is the entire content of the case's quantum theory.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, in the background-field organisation. The
generating functional, the source roster and the connected functional are the parent's and are not re-derived.

**Position.** The chain article of *Biquaternion Universe Primordial Model Massless-Scalar*. A carry: its
statement is the structure of the Gaussian and of the zero-mode bookkeeping, and it hands the computation to
*The Regulator and the Subtraction* and to *The Effective Theory*.

## The Functional

With one source per carrier,

$$
Z[J]=\int\mathcal D\Xi\,\mathcal D\xi\,\mathcal D\bar\xi\,\mathcal DA\,\mathcal Dc\,\mathcal D\bar c\;
\exp\Bigl(2\pi i\bigl(S_{\imath_{\Xi}=\imath_{s}=0}+\text{source pairings}\bigr)\Bigr),
\qquad
W=-\frac{i}{2\pi}\ln Z,\qquad
\Gamma[\Phi]=W[J]-\int J\Phi .
$$

The six measures and the Faddeev–Popov insertion are the parent's. The action is the case's nine rows, and the
only difference from the parent's functional is the two missing quadratic terms inside $S$.

**The fermion integral.** The eight Weyl fields enter quadratically:

$$
\int\mathcal D\xi\,\mathcal D\bar\xi\;\exp\Bigl(2\pi i\int\bar\xi\bigl(\mathbf{D}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1\bigr)\xi\Bigr)
=\det\bigl(\mathbf{D}+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1\bigr),
$$

and at $\Xi=0$ this is $\det(\mathbf{D})$, the massless determinant. Neither Yukawa row moved, so the fermion step
is the parent's in form and its value changes only because the background does.

**The ghost and connection integrals.** They are the parent's, field-dependent through $A$ and independent of
the scalar. They are the part of the chain the case does not touch at all.

**The two functionals, in one line each.** $W$ is the sum of connected vacuum diagrams and $\Gamma$ is the sum of
1PI ones; the case changes neither definition and changes the propagator inventory: every scalar propagator is
$1/k^{2}$.

## The Scalar Gaussian

**The operator.** Expand about a background $\bar\Xi$: $\Xi=\bar\Xi+\eta$. The quadratic piece is

$$
S^{(2)}=\int\eta\Bigl(-D^{2}+H(\bar\Xi)\Bigr)\eta,
\qquad
H_{ij}(\bar\Xi)=\frac{\partial^{2}V}{\partial s_{i}\partial s_{j}}\Big|_{\bar\Xi},
$$

with $s_{i}$ the sixteen canonically normalised real components, $\operatorname{tr}\Xi^{2}=\sum s_{i}^{2}$. The
Gaussian gives $\det(-D^{2}+H)^{-1/2}$.

**At the symmetric point the operator is the kinetic term alone.** $V$ is homogeneous of degree four, so
$\partial^{2}V/\partial s_{i}\partial s_{j}$ is homogeneous of degree two and vanishes at $\bar\Xi=0$. Hence

$$
H(0)=0,\qquad S^{(2)}_{\text{free}}=\int\eta\,(-D^{2})\,\eta,\qquad
Z_{\text{free}}=\det\bigl(-D^{2}\bigr)^{-1/2}\ \text{on sixteen components}.
$$

This is the case's signature: the free scalar is sixteen copies of one massless field, and there is no direction
in which the operator has a gap.

**The zero modes.** A constant $\eta$ has $D^{2}\eta=0$, so every constant shift of the sixteen components is a
zero mode of the quadratic operator. The determinant therefore vanishes, and $Z_{\text{free}}$ is not defined
without two things: a finite volume, which discretises the spectrum and puts the constant modes at $k=0$ but
still in the product, and an infrared regulator, which removes them or gives them a small mass. The constant
modes are the sixteen zero modes of the spectrum, seen as a degeneracy of the free determinant.

**Why the zero modes are not an artefact.** They are the statement that the potential is flat to second order at
$\Xi=0$ along all sixteen directions. A zero mode of the quadratic operator and a flat direction of the potential
are two names for the same fact, and the case has sixteen of each. The sibling case had fifteen and one, and its
determinant was saved by the one.

## The Reorganisation of the Loop Expansion

**The ordinary counting.** In a theory with a mass $m$ the loop expansion is an expansion in $\frac{1}{2\pi}$ at fixed
$m$, and the logarithmic corrections are functions of $\ln(k^{2}/m^{2})$. The mass provides the scale that makes
$\ln$ well defined and gives the series a small parameter when the external momentum is far from $m$.

**The counting here.** There is no $m$. The only dimensionful quantity in the classical action is the
renormalisation scale $\mu$ that the regulator introduces, and the only dimensionless quantities are the
couplings. So the loop expansion is an expansion in the quartics — $\frac{\lambda_{i}}{2\pi}$, $\frac{g_{4}^{2}}{2\pi}$,
$\frac{y^{2}}{2\pi}$ — and its logarithms are $\ln(k^{2}/\mu^{2})$. The series is well defined; what it lacks is a
preferred scale to evaluate it at.

**The consequence.** The one-loop effective potential is not a small correction to a tree mass: it is the first
term in the whole expansion that is not the tree potential, and it is the term that must supply every scale the
tree does not have. That is why the effective-theory article, and not the chain, is the category's central
article.

**The three functionals in the expansion.** $Z$ is a sum over closed diagrams, $W$ over connected ones, $\Gamma$
over 1PI ones. The tree $\Gamma$ is $S$; the one-loop $\Gamma$ is $\tfrac12\operatorname{STr}\ln$ of the
quadratic operator; the two-loop term is the first with a vertex. The chain's job is to say that the first
nontrivial term is the one-loop one and that it is a *superdeterminant* over the four carriers.

## The Free Determinant and the Flat Volume

**The product form.** In a finite volume $V_{4}$ with periodic boundary conditions the momenta are discrete:

$$
Z_{\text{free}}=\prod_{k}\Bigl(k^{2}\Bigr)^{-16/2}=\Bigl(\prod_{k}k^{2}\Bigr)^{-8},
$$

the exponent eight being sixteen components times one half. The product includes $k=0$, where the factor is zero,
so $Z_{\text{free}}$ vanishes as written and its logarithm diverges.

**The volume.** The zero-mode integral is the integral over the constant part of $\Xi$, which is a non-compact
direction with infinite range and a flat integrand at tree level. It contributes a factor of the volume of the
target space, $\int d^{16}s$, and it must be divided out or regulated. The correct statement is that the
*free* theory has no normalisable ground state in infinite volume, because the potential is flat everywhere at
quadratic order; the interacting theory does not, because the quartic confines the constant mode.

**The regulator that makes it finite.** Two operations, either of which suffices, and the case uses both
sequentially. A mass regulator $H\to H+\epsilon$ gives the constant modes a small mass and makes the product
converge; an infrared cutoff on the momentum integral does the same. The regulator article fixes which is used
and shows that the $\epsilon\to0$ limit of the *sum* over the sixteen exists, even though the limit of each
factor does not.

**The flat volume is a physical statement.** It says that at tree level the sixteen directions cost nothing, so
the partition function counts them with infinite weight. That is the same fact as the sixteen zero modes, read
at the level of the measure rather than the spectrum. It is the reason the one-loop potential, not the free
theory, decides where the field sits.

## Why the Loop Is Organised by the Quartics

**No mass to order by.** A loop with $L$ loops and $V$ quartic vertices scales as $\frac{1}{(2\pi)^{L}}$ times a product of
couplings, and every internal scalar line contributes $1/k^{2}$. With no mass in the propagator the only
dimensionful objects are the external momenta and $\mu$, so each diagram is a homogeneous function of them, and
the whole series reorganises into powers of the quartics times logarithms of dimensionless ratios.

**The consequence for the coefficient.** The one-loop coefficient $A(\mathsf U_{\mathrm{dir}})$ is a sum of squares of the
couplings — $\operatorname{tr}H^{2}$, $g_{4}^{4}\sum w^{2}$, $y^{4}$ — and not a sum of masses. That is the
structural statement the coefficient article takes as its starting point: the case's one-loop coefficient is
quadratic in the couplings because there is no mass to make it linear.

**The one term that is not a square.** The constant part $B$ contains $\ln k_{i}$ and is not a polynomial in the
couplings; it is what carries the direction dependence that the coefficient $A$ alone does not. The chain says
that both are present and that the split between them is the subject of the effective-theory article.

## What the Chain Does Not Do

It does not re-derive the generating functional, the source roster or the connected functional, which are the
parent's. It does not regulate the determinants or perform the subtraction, which is the regulator article's. It
does not evaluate $A(\mathsf U_{\mathrm{dir}})$ or minimise the potential, which is the effective-theory article's. It does not
choose between a mass regulator and a momentum cutoff: it states that either makes the Gaussian finite and
leaves the choice to the article that does the sum.

## Checks

1. The fluctuation operator is $-D^{2}+H(\bar\Xi)$, and $H(\bar\Xi)$ is homogeneous of degree two in $\bar\Xi$,
   so $H(0)=0$.
2. The free scalar is sixteen copies of a massless field; no direction has a gap.
3. Every constant shift is a zero mode of $-D^{2}$, so the free determinant vanishes without a volume and an
   infrared regulator.
4. In a finite volume, $Z_{\text{free}}=(\prod_{k}k^{2})^{-8}$, and the $k=0$ factor is the divergence.
5. The one-loop coefficient is a sum of squares of couplings, not of masses.
6. The two quadratics are absent from the action, so no mass term appears anywhere in the chain.
7. The fermion and ghost steps are the parent's, and only the scalar step changes.

## Five-Sentence Summary

1. The generating, connected and effective functionals are the parent's with the two quadratic terms deleted from
   the action, and no field is removed.
2. The scalar fluctuation operator is $-D^{2}+H$ with $H(0)=0$ on all sixteen components, so the free scalar is
   sixteen massless copies of one field.
3. Every constant shift is a zero mode, the free determinant vanishes, and a finite volume plus an infrared
   regulator are required before the Gaussian means anything.
4. With no mass anywhere, the loop expansion is organised by the quartics, and the one-loop coefficient is a sum
   of squares of couplings rather than of masses.
5. The one-loop effective potential is therefore the first and only nontrivial term of the chain, and the whole
   quantum content of the case sits in it.

## One-Sentence Version

A Gaussian with sixteen zero modes and no mass anywhere: the free determinant is divergent, the expansion is
organised by the quartics, and every scale the case will ever have must come out of the one-loop potential.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Z[J]$, $W[J]$, $\Gamma[\Phi]$ | generating, connected and 1PI functionals |
| $H(\bar\Xi)$ | the Hessian of $V$ at the background, in canonical components |
| $s_{i}$ | the sixteen real components, $\operatorname{tr}\Xi^{2}=\sum s_{i}^{2}$ |
| $V_{4}$ | the finite volume used to discretise the momenta |

## Further Reading

- [The Regulator and the Subtraction of the Massless-Scalar Case](the-regulator-and-the-subtraction-of-the-massless-scalar-case.html). The step after this one.
- [The Effective Theory of the Massless-Scalar Case](the-effective-theory-of-the-massless-scalar-case.html). Why the loop is the whole quantum theory here — to follow.
- [The Generating Functional of the Primordial Model](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html). The parent's sources.
- [The Connected Functional of the Primordial Model](the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit.html). The parent's Gaussian and classical limit.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
