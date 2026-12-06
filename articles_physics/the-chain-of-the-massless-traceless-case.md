# __The Chain of the Massless-Traceless Case: A Gaussian With Zero Modes and the Determinant That Needs the Loop__

----> <a href="../articles_physics_simplified/the-chain-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The chain goes from the action to the generating functional, then to the connected functional,
then to the effective action. The first step is a Gaussian integral over the scalar. What does that step look
like when fifteen of the sixteen directions have no mass?

**The answer.**

$$
\boxed{\;\text{the fluctuation operator is }-D^{2}+H(\Xi)\text{ with }H=0\text{ on fifteen directions at }\Xi=0;\ \text{the free determinant is infrared-divergent and mass-independent, so the loop expansion is organised by the quartics and the one-loop potential is its first nontrivial term.}\;}
$$

**The three statements.** First, the chain's objects — measures, sources, the fermion determinant, the ghost
determinant — are the parent's, because no field was removed. Second, the scalar fluctuation operator is
$-D^{2}+H(\Xi)$ with $H$ the Hessian of the potential, and at $\mu_{\Xi}=0$ and $\Xi=0$ that Hessian vanishes
identically on the fifteen, so the fifteen's Gaussian is the massless one and its determinant is both
infrared-divergent and independent of any mass. Third, that is not a defect of the expansion but its
reorganisation: with no mass gap the loop counting is by powers of the quartics, and the one-loop effective
potential is the first term that knows about the potential's shape.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, in the background-field organisation. The generating
functional, the source roster and the connected functional are the parent's and are not re-derived.

**Position.** The chain article of *Biquaternion Universe Primordial Model Massless-Traceless*. A carry: its
statement is the structure of the Gaussian, and it hands the computation to §*The Regulator* and §*The Effective
Theory*.

## The Functional

With one source per carrier,

$$
Z[J]=\int\mathcal D\Xi\,\mathcal D\xi\,\mathcal D\bar\xi\,\mathcal DA\,\mathcal Dc\,\mathcal D\bar c\;
\exp\Bigl(\frac{2\pi i}{h}\bigl(S_{\mu_{\Xi}=0}+\text{source pairings}\bigr)\Bigr).
$$

The six measures and the Faddeev–Popov insertion are the parent's. The action is the case's ten rows, and the
only difference from the parent's functional is the missing $\mu_{\Xi}$ term inside $S$.

**The fermion integral.** The eight Weyl fields enter quadratically:

$$
\int\mathcal D\xi\,\mathcal D\bar\xi\;\exp\Bigl(\frac{2\pi i}{h}\int\bar\xi\bigl(iD\!\!\!/+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1\bigr)\xi\Bigr)
=\det\bigl(iD\!\!\!/+y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1\bigr).
$$

At $\Xi=0$ this is $\det(iD\!\!\!/)$, the massless determinant. It is the parent's operator evaluated at the
case's background; neither Yukawa row moved, so the fermion step is unchanged in form and its value changes only
because the background does.

**The ghost and connection integrals.** They are the parent's, field-dependent through $A$ and independent of
the scalar. They are the part of the chain the case does not touch at all.

## The Scalar Gaussian

**The operator.** Expand about a background $\bar\Xi$: $\Xi=\bar\Xi+\eta$. The quadratic piece is

$$
S^{(2)}=\int\eta\Bigl(-D^{2}+H(\bar\Xi)\Bigr)\eta,
\qquad
H_{ij}(\bar\Xi)=\frac{\partial^{2}V}{\partial\eta_{i}\partial\eta_{j}}\Big|_{\bar\Xi},
$$

and the Gaussian gives $\det(-D^{2}+H)^{-1/2}$.

**At the symmetric point.** With $\bar\Xi=0$ and $\mu_{\Xi}=0$,

$$
H(0)=\operatorname{diag}\bigl(\underbrace{0,\dots,0}_{15},\;4\mu_{s}\bigr)
$$

in the $\mathbf{15}\oplus\mathbf 1$ decomposition. So the determinant factorises,

$$
\det\bigl(-D^{2}+H(0)\bigr)=\det\bigl(-D^{2}\bigr)^{15}\det\bigl(-D^{2}+4\mu_{s}\bigr),
$$

and the fifteen's factor is the *massless* determinant: fifteen copies of $\det(-D^{2})$.

**Why that determinant is both divergent and trivial.** $\det(-D^{2})$ is infrared-divergent at zero momentum
and carries no scale: $-\ln\det(-D^{2})=\tfrac12\sum_{i}\int\ln k^{2}$ is a field-independent constant that the
regularisation removes and that cannot depend on any mass, because there is no mass in it. So the free scalar
step contributes nothing to any physical quantity, and its divergence is a bookkeeping artefact of the
Gaussian — not a statement about the phase.

**What is left.** The first term that depends on the potential is the one-loop term in a background, i.e. the
determinant of $-D^{2}+H(\bar\Xi)$ at $\bar\Xi\neq0$, which is exactly the object §*The Effective Theory*
computes.

## The Reorganisation of the Loop Expansion

**In a massive theory.** The Gaussian has a gap $m^{2}=\mu_{\Xi}$, and the loop expansion is an expansion in
$\frac{h}{2\pi}$ about a saddle with a mass scale. Each loop brings a factor of the coupling over $16\pi^{2}$ times a
logarithm of the mass, and the potential's shape is a correction to a mass term that dominates.

**Here.** There is no gap in the fifteen, so the same expansion has no mass to organise it. The quartics are
marginal, the classical potential is scale invariant, and the one-loop term is not a correction to a mass term —
it is the first term that has any dependence on the amplitude at all. That is the precise sense in which the
case's central computation is not a correction but a generation.

**The expansion parameter.** It is the quartics over $16\pi^{2}$, together with the gauge and Yukawa
contributions, and it is small in the phase: $\alpha_{4}/\pi$ is $1.85\%$ at $M_{\mathrm{VR}}$ and falls as the
energy rises. So the one-loop term is a good approximation and the two-loop term is a small correction, which is
what makes the category's central computation a computation rather than a schematic.

**What the counting does not fix.** Whether the one-loop term has a minimum, and where. That is a question about
the coefficients, and it is answered by the determinant, not by the power counting.

## The Free Determinant and the Flat Volume

**The free case, exactly.** At $\Xi=0$ the fluctuation operator is $-\partial^{2}$ on sixteen components, so the
one-loop determinant is $\det(-\partial^{2})^{-16/2}$ formally — a field-independent constant divided by a
volume. The qualifier is the point: for a massless field the operator has a zero mode at $\mathbf k=0$, and on a
finite volume of size $L^{4}$ the determinant is proportional to $L^{-16}$, i.e. to the inverse volume. So

$$
\det\bigl(-\partial^{2}\bigr)^{-8}=\text{(field-independent)}\times V^{-16},
$$

and the field dependence cancels between configurations of the same volume. That is why the loop expansion is
organised by the quartics and not by the free determinant: the free part contributes a constant to the vacuum
energy density and nothing to the differences the case cares about.

**The zero mode's two meanings.** The fifteen massless directions have a zero mode at $\mathbf k=0$ — a constant
shift of the field — and the trace does not. In the Gaussian integral the fifteen's zero modes make the
quadratic form singular, so the integral over those directions is not Gaussian at all: it is the integral over
the flat manifold, which diverges with the volume. In the background-field method the same fact appears as the
statement that the Hessian has zero eigenvalues, and the standard cure is to integrate only over the directions
transverse to the flat manifold and to treat the flat directions exactly. The case's flat manifolds are
compact (the orbits) times a scale (the amplitude), so "the integral over the flat directions" is finite for the
orbit and logarithmic for the scale.

**What the flat volume does to the loop.** The scale integral is $\int d\ln\phi$, and the one-loop potential's
logarithm is exactly that integral: $A\ln(\phi^{2}/\mu^{2})$ is the running of the quartic couplings along the
flat direction. So the "flat volume" and "the logarithm" are two names for the same object, and the case's
one-loop potential can be read as the statement that the flat direction is not flat at one loop — it is
logarithmically curved. The article's boxed claim, "the free determinant is infrared-divergent and
mass-independent", is that statement in the free limit.

## Why the Loop Is Organised by the Quartics

**The scaling argument.** At one loop each quartic vertex brings a factor $\lambda$ and each loop a factor
$1/16\pi^{2}$ times a logarithm; so the one-loop potential is $\lambda^{2}\phi^{4}\ln$ and the two-loop is
$\lambda^{3}\phi^{4}\ln^{2}$, with the expansion parameter $\lambda\ln(\phi/\mu)/16\pi^{2}$. In the parent the
same expansion is organised by $\mu_{\Xi}$, because the tree potential at the symmetric point is
$\mu_{\Xi}\phi^{2}$ — quadratic and large — and the loop is a correction to it. In the case the tree potential at
the symmetric point is *zero* (no mass term, and the quartic vanishes at $\phi=0$ faster), so there is no
leading term to correct: the loop is the leading term. That inversion is the reason the case exists as a
category rather than a paragraph in the parent.

**The three-term structure.** The one-loop potential has exactly three pieces and they scale differently:
$f(\mathsf U_{\mathrm{dir}})\phi^{4}$ from the tree quartics, $A(\mathsf U_{\mathrm{dir}})\phi^{4}\ln(\phi^{2}/\mu^{2})$ from the loop, and
$B(\mathsf U_{\mathrm{dir}})\phi^{4}$ from the finite part. The first is scale-independent, the second is the only one that knows
about $\mu$, and the third is scheme-dependent. A one-loop computation that drops $B$ gets the minimum's
location wrong by a factor of $\sqrt e$; one that drops $f$ gets the direction wrong; one that drops $A$ gets
nothing at all. The case's articles are organised along this line, one article per piece.

**What would break the organisation.** A large $\mu_{s}$ would put the trace's mass above the loop's scale, and
then the trace would have to be integrated out first, producing the $(\operatorname{tr}\Xi_{0}^{3})^{2}/\mu_{s}$
operator of the action article and a matching correction to $A$. The article states the condition
$\phi^{2}\ll\mu_{s}$ under which the simple three-term structure holds, and it does not compute the matched
version — that is a two-scale problem, not a one-loop one.

## What the Chain Does Not Do

It does not re-derive the generating functional or the connected functional, which are the parent's. It does not
compute the determinant, which is §*The Effective Theory*'s. It does not define the infrared regulator, which is
§*The Regulator*'s. And it does not claim that the massless determinant is finite: it claims that its divergence
is field-independent, which is the statement that matters.

## Checks

1. The measures, sources and ghost insertion are the parent's; the only change in $S$ is the missing
   $\mu_{\Xi}\operatorname{tr}\Xi^{2}$.
2. The fermion determinant is the parent's operator at the case's background; it is $\det(iD\!\!\!/)$ at
   $\Xi=0$.
3. $H(0)=\operatorname{diag}(0,\dots,0,4\mu_{s})$ in the $\mathbf{15}\oplus\mathbf1$ decomposition.
4. The scalar determinant factorises into fifteen massless factors and one massive factor.
5. $\ln\det(-D^{2})$ is field-independent and carries no scale.
6. The loop expansion is organised by the quartics over $16\pi^{2}$; the one-loop potential is its first
   nontrivial term.

## Summary

The chain is the parent's chain with a Gaussian that has no gap in fifteen directions. The fermion and ghost
steps are unchanged in form, the scalar step factorises into fifteen massless determinants and one massive one,
and the massless factor is a field-independent constant with an infrared divergence that the regularisation
removes. What remains is the determinant of $-D^{2}+H(\bar\Xi)$ at a nontrivial background — the one-loop
effective potential — which in this case is not a correction to a mass term but the first object in the theory
that depends on the amplitude.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $H(\bar\Xi)$ | the Hessian $\partial^{2}V/\partial\eta_{i}\partial\eta_{j}$ at the background |
| $\det(-D^{2}+H)^{-1/2}$ | the scalar Gaussian |
| $\alpha_{4}/\pi$ | the expansion parameter, $1.85\%$ at $M_{\mathrm{VR}}$ |

## Further Reading

- [The Generating Functional of the Primordial Model](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html). The functional.
- [The Connected Functional of the Primordial Model](the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit.html). The free Gaussian.
- [The Regulator and the Subtraction of the Massless-Traceless Case](the-regulator-and-the-subtraction-of-the-massless-traceless-case.html). How the divergences are defined.
