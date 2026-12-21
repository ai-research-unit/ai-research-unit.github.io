# __The Diagram and the Cross Section of the Massless-Scalar Case: Sixteen Massless Propagators and a Sixteen-Channel Infrared__

----> <a href="../articles_physics_simplified/the-diagram-and-the-cross-section-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** A diagram is a set of propagators joined at vertices. Which propagators does the case have, which
vertices join them, and what does a cross section look like when every scalar line is massless?

**The answer.**

$$
\boxed{\;\text{one scalar propagator, } i\delta_{ab}/k^{2},\ \text{for all sixteen};\ \text{soft and collinear poles on every scalar leg};\ \text{no partonic cross section is finite, and the generated mass is what makes one.}\;}
$$

**The three statements.** First, the propagator inventory is the parent's except that the scalar's single
$i/(k^{2}-\mu_{\Xi})$ and the trace's $i/(k^{2}-4\mu_{s})$ are replaced by one $i/k^{2}$ for all sixteen: there are
two scalar poles fewer and one propagator more, and the one propagator is degenerate sixteen ways. Second, the
vertices are the parent's seven types, so the amplitude's numerator is unchanged and only the denominators move.
Third, the consequence is that every partonic cross section with an external or internal scalar is infrared
divergent, that the divergences are the standard soft and collinear ones with the theory's own splitting
functions, and that the object which makes an observable finite is the same one-loop mass that makes the phase
have a scale.

**What is sharper here than in the sibling case.** The massless-traceless case had one massive scalar line, and
that line's propagator cut off the collinear region in one channel. Here every scalar line is massless, so the
sixteen channels are degenerate and the infrared is a single problem with a sixteen-fold multiplicity — not a set
of problems that can be separated by a mass.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, at tree level plus the one-loop statements the
article makes explicitly. No cross section is computed to a number.

**Position.** The diagram article of *Biquaternion Universe Primordial Model Massless-Scalar*. It fixes the
propagators, the vertex list, the infrared structure and the form of the $2\to2$ amplitude; it hands the
resummation to the effective-theory article.

## The Propagators

$$
\bigl\langle s_{a}(k)s_{b}(-k)\bigr\rangle=\frac{i\delta_{ab}}{k^{2}+i\epsilon},
\qquad a,b=1,\dots,16,
$$

with $s_{a}$ the sixteen canonically normalised real components. The gauge and fermion propagators are the
parent's and are massless above $M_{\mathrm{VR}}$.

**Three consequences, each a statement about a pole.**

- **There is one scalar pole, at $k^{2}=0$, and it is sixteen-fold degenerate.** No direction has a different pole
  from any other; the trace is not distinguished by its propagator.
- **There is no threshold at a nonzero invariant mass.** In the parent the lightest scalar could be produced on
  shell at $\sqrt{\mu_{\Xi}}$ and the trace at $2\sqrt{\mu_{s}}$; here nothing can be, so every scalar production
  channel has its threshold at zero.
- **The propagator is diagonal in the canonical basis at tree level.** The mixed propagator
  $\langle s_{a}s_{b}\rangle$ with $a$ in the trace direction and $b$ orthogonal is zero, because the free
  Lagrangian is $\tfrac12(\partial s_{a})^{2}$ with no mass matrix at all. There is no block structure to keep
  apart, and there is no mixing to remove.

**What the propagator does not carry.** No width, no mass, no subtraction point. Its only dimensionful parameter
is the momentum, so every tree amplitude built from it is a homogeneous function of the external momenta of degree
$4-n$ for $n$ external legs, and every loop amplitude is homogeneous up to the logarithm $\ln(k^{2}/\mu^{2})$. That
homogeneity is the diagram-level statement of "the tree has no scale".

## The Vertices That Matter

The list is the parent's seven types. Three carry this article:

- **$\Xi\Xi\Xi\Xi$** from rows $6$–$9$: four-point, momentum-independent, with the index structure of the four
  quartics. This is the vertex that closes the one-loop scalar self-energy and gives the $2\to2$ contact term.
- **$A\Xi\Xi$ and $AA\Xi\Xi$** from row $3$: one derivative and none. These give the gauge contribution to the
  self-energy and the scalar pair production by two connections.
- **$\bar\xi\xi\Xi$** from rows $10$ and $11$: $\Xi_{0}$ in row $10$ and the trace in row $11$, both with the full
  Yukawa numbers, and neither projected.

**What is not in the list.** A scalar two-point vertex. Every diagram whose topology needs one — the mass
insertion, the scalar tadpole with a mass, the mixing of the trace with the fifteen through a mass matrix — has no
representative. That is the whole diagrammatic content of the case's two deletions.

**The vertex symmetry factors.** Unchanged, because the monomials are unchanged. A reader recomputing the
four-scalar vertex should get the parent's combinatorics: the four quartics contribute with the permutations of
their index contractions, and $\lambda_{3}$ and $\lambda_{4}$ contribute only when at least two of the four legs
are in the trace direction.

## The Infrared Structure

**Soft divergences.** A scalar emitted with $k\to0$ gives $1/k^{2}$, and the non-derivative quartics' vertex does
not vanish at $k=0$. So every amplitude with an internal or emitted scalar has a soft pole, and the pole's residue
is the tree amplitude with the soft scalar replaced by a zero-momentum one — the standard universal structure,
with the sixteen components' indices carried through.

**Collinear divergences.** A massless scalar emitted parallel to a massless fermion or to another scalar gives a
collinear pole. The residues are the theory's splitting functions, and they are the parent's because the vertices
are: the same $\Xi\Xi\Xi\Xi$, the same $\bar\xi\xi\Xi$, with no mass to regulate the collinear region.

**Why there is no cancellation between sectors.** In the parent the massive trace's propagator cut off the
collinear region wherever a trace line was exchanged, and the sum of the fifteen's and the trace's contributions
was finite in the channels where the two graphs interfered. Here there is no massive line, so there is nothing to
cancel against: the divergences add, and the multiplicity is sixteen.

**Which cross sections are finite.** Only infrared-safe ones: an observable insensitive to a soft emission and to a
collinear splitting. A partonic cross section with isolated massless scalars in the final state is not such an
observable, and its divergences are the theory's statement that the phase has massless carriers and no scale.

**What resums them.** The long-distance part of the amplitude is the same object as the effective potential's
logarithm: a mass in the propagator would cut the divergence off at $k^{2}\sim m^{2}$, and the generated mass does
exactly that. So the resummation of the leading logs and the generation of the scale are one computation seen
twice — which is why this article hands the resummation to the effective-theory article and does not perform it.

**The identity's exception, at the level of diagrams.** If the vacuum sits at $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$ the
connections stay massless, so a soft *gauge* boson's divergence is not cut by any gauge mass; only the scalars'
masses cut theirs. The infrared structure of the broken phase therefore depends on which direction is chosen, and
the identity is the direction in which the gauge infrared survives.

## The One-Loop Self-Energy

**The four contributions.** The scalar loop from $\lambda_{1},\lambda_{2},\lambda_{3},\lambda_{4}$; the gauge loop
from $g_{4}$; the fermion loop from $y$ and $y'$; and — this is the case's own counting — no trace loop separate
from the scalar one, because the trace is one of the sixteen.

$$
\Sigma_{ab}(p)=\Sigma^{(\Xi)}_{ab}(p)+\Sigma^{(A)}_{ab}(p)+\Sigma^{(\xi)}_{ab}(p).
$$

**At $p=0$.** The self-energy is the second derivative of the effective potential at the background. At $\Xi=0$ it
is a constant plus a logarithm:

$$
\Sigma_{ab}(0)=\delta_{ab}\Bigl(\frac{\digamma_2}{16\pi^{2}}\Lambda^{2}+\digamma_0\ln\frac{\Lambda}{\mu}+\text{finite}\Bigr),
$$

with $\digamma_2$ proportional to the supertrace of the mass-squared matrix, $\operatorname{STr}M^{2}$, and $\digamma_0$ the
coefficient of the quartic running.

**The check that keeps the article honest.** $\digamma_2=0$ in a gauge-invariant scheme, because the supertrace
vanishes: the scalar trace cancels against the gauge and fermion traces. So the quadratic divergence is *absent*,
not subtracted — the case has no mass counterterm to absorb it, and does not need one. What survives is $\digamma_0$,
the logarithmic running of the quartic, which is a coupling's running and not a mass.

**What is generated where.** A mass is not generated at $\Xi=0$: the self-energy there is a constant and a
logarithm, both absorbed. The mass the case talks about is the curvature at the *minimum* of
$V_{\mathrm{eff}}$, which is a different point and a different computation — the effective-theory article's.

**The diagrams that matter for the category.** The four-point function at one loop, because it is the quartics'
running; the two-point function in a background, because it is the effective potential's second derivative; and
the three-point function, because it is the cubic coupling that the flat direction's lifting generates. None is
computed here.

## The $2\to2$ Amplitude, Written

**The channels.** For $s_{a}s_{b}\to s_{c}s_{d}$ at the symmetric point, the only tree contribution is the contact
term from the four quartics:

$$
\mathcal M_{0}=\mathcal M_{\lambda_{1}}+\mathcal M_{\lambda_{2}}+\mathcal M_{\lambda_{3}}+\mathcal M_{\lambda_{4}},
\qquad
\mathcal M_{\lambda_{i}}\ \text{momentum-independent}.
$$

A displaced background adds $s$-, $t$- and $u$-channel exchanges of the background's quanta, each with a
propagator $1/(k^{2}-h_{j}\xi^{2})$ where $h_{j}\xi^{2}$ is the exchanged mode's mass. At $\Xi=0$ all three
exchanges are absent, because the cubic vertex that would attach them is proportional to the background.

**The index structure.** The contact term's four index structures are those of $\operatorname{tr}\Xi^{4}$,
$(\operatorname{tr}\Xi^{2})^{2}$, $(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ and
$(\operatorname{tr}\Xi)^{4}$. The last two involve the trace components of the external legs; a reader who uses
only the first two has computed a fifteen-component amplitude and dropped $\lambda_{3}$ and $\lambda_{4}$.

**The one-loop correction.** It is the sum of the $s$-, $t$- and $u$-channel bubble and triangle diagrams plus the
box, with massless internal lines. Its divergent part is proportional to the tree amplitude times
$1/\varepsilon$ from the ultraviolet and times $\ln(s/\mu^{2})$ from the infrared, and its finite part carries the
running of the four quartics.

**The colour and flavour sums.** Trivial for the scalars in the canonical basis and the parent's for the fermions;
no sum over a mass spectrum, because there is only one mass (zero).

## The Cross Section and Its Logarithm

**The partonic cross section.** $\sigma\propto\lvert\mathcal M_{0}\rvert^{2}/s$ at tree level, with
$\lvert\mathcal M_{0}\rvert^{2}$ a quartic polynomial in the couplings and a rational function of the scattering
angle from the index contractions. It is finite at tree level and has no scale in it: the cross section is a pure
number times $1/s$.

**At one loop.** The correction is $\lvert\mathcal M_{0}\rvert^{2}\cdot(\alpha_{i}/4\pi)\bigl(\digamma_{\mathrm{adm}}\ln(s/\mu^{2})+d\bigr)$ with $\digamma_{\mathrm{adm}}$ the coefficient of the quartic's anomalous dimension in that channel. The
logarithm is large when $s\gg\mu^{2}$ — which, since the only other scale is $\xi_{*}\ll\mu$, is the generic
regime — and it must be resummed.

**The resummed form.** Substituting the running couplings at the scale $\sqrt{s}$ sums the leading logs; the result
is the tree cross section with $\lambda_{i}(\sqrt{s})$ in place of $\lambda_{i}(\mu)$. At $\sqrt{s}\sim\xi_{*}$,
where the running couplings are evaluated at the generated scale, the logarithm is of order
$\ln(\xi_{*}^{2}/\mu^{2})=-\tfrac12-f/A-\digamma_{\mathrm{adm}}$, which is the transmutation exponent. **The cross section's logarithm
and the condensate's scale are the same number**, and that is the article's sharpest statement.

**What the cross section cannot be.** It cannot be a partonic cross section with an isolated massless scalar in the
final state: such an object is not infrared-safe, and its divergences are not an error but the statement that the
final state must be defined with a resolution. It cannot be a resonance scan: there is no resonance at tree level,
and at one loop the "resonance" is a curvature, not a pole of fixed width.

**What it would take to make it an observable.** A jet definition, or the inclusive sum over the degenerate
sixteen, or the evaluation in the broken phase where the masses $h_{i}\xi_{*}^{2}$ provide the cutoff. All three
are the same physics in different language, and none is computed here.

## What the Article Does Not Do

It does not compute a cross section to a number, a Wilson coefficient or a splitting function. It does not perform
the resummation, which is the effective-theory article's in its leading-log form. It does not construct the
infrared-safe observable, which would need a jet definition the corpus does not supply. It does not use a mass as
an infrared regulator: the only mass in the phase is $\xi_{*}$, and it is an output.

## Checks

1. One scalar propagator, $i\delta_{ab}/k^{2}$, sixteen-fold degenerate.
2. No scalar pole at a nonzero invariant mass; every scalar threshold is at zero.
3. The tree mixed propagator vanishes, because the free Lagrangian has no mass matrix.
4. The tree amplitude is homogeneous in the momenta; the loop's only scale is $\ln(k^{2}/\mu^{2})$.
5. $\operatorname{STr}M^{2}=0$, so the quadratic divergence of the self-energy is absent, not subtracted.
6. No mass is generated at $\Xi=0$; the mass is the curvature at the minimum.
7. The soft and collinear poles add across the sixteen, with nothing to cancel them.
8. At the identity minimum the gauge infrared survives, because $g_{4}v=0$ there.
9. The one-loop logarithm at $\sqrt{s}\sim\xi_{*}$ equals the transmutation exponent.

## Five-Sentence Summary

1. One propagator, $i/k^{2}$, for all sixteen scalars: no massive line, no nonzero threshold, no block structure.
2. The vertices are the parent's seven types, and the only missing object is the scalar two-point vertex.
3. Every scalar leg carries soft and collinear poles, and nothing cancels them, because there is no massive sector.
4. The one-loop self-energy's quadratic divergence is absent by $\operatorname{STr}M^{2}=0$, so the case needs no
   mass counterterm and generates no mass at the symmetric point.
5. The $2\to2$ cross section is a pure number over $s$ at tree level, gains $\ln(s/\mu^{2})$ at one loop, and its
   resummation at $\sqrt{s}\sim\xi_{*}$ is the transmutation exponent itself.

## One-Sentence Version

Sixteen degenerate massless scalar propagators, the parent's vertices, a sixteen-fold infrared, and a cross section
whose logarithm is the condensate's transmutation exponent.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $s_{a}$ | the sixteen canonically normalised real components |
| $\mathcal M_{0}$ | the tree $2\to2$ amplitude, the four quartics' contact terms |
| $\Sigma_{ab}(p)$ | the one-loop scalar self-energy |
| $h_{j}\xi^{2}$ | the exchanged mode's mass at a displaced background |

## Further Reading

- [The Applications of the Massless-Scalar Case](the-applications-of-the-massless-scalar-case.html). Which processes are in question.
- [The Regulator and the Subtraction of the Massless-Scalar Case](the-regulator-and-the-subtraction-of-the-massless-scalar-case.html). Why the quadratic divergence is absent.
- [The Effective Theory of the Massless-Scalar Case](the-effective-theory-of-the-massless-scalar-case.html). The resummation and the scale.
- [The Feynman Rules of the Primordial Model](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The vertices.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
