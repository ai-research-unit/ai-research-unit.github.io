# __The Diagram and the Cross Section of the Massless-Traceless Case: Massless Scalar Propagators and the Infrared__

----> <a href="../articles_physics_simplified/the-diagram-and-the-cross-section-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The diagrams are the parent's vertex list on the case's propagators. What does a massless scalar
propagator do to a cross section?

**The answer.**

$$
\boxed{\;\text{the vertices are the parent's; the fifteen's propagator is }i/k^{2}\text{; every amplitude with a fifteen in it is infrared-divergent in the soft and collinear regions; and the one-loop self-energy is the mass the tree does not supply.}\;}
$$

**The three statements.** First, no vertex is missing: the deletion removes a two-point term, which is a
propagator and not a vertex. Second, the fifteen's propagator is $i/k^{2}$ with the adjoint index and the
trace's is $i/(k^{2}-4\mu_{s})$, so the two scalar sectors are distinguished by a pole and not by a coupling.
Third, the amplitudes that carry a fifteen have the standard soft and collinear divergences of a massless
theory, and they are cancelled or resummed by the same long-distance physics that generates the scale.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, at the level of perturbation theory in the ten-row
action. The rules are the parent's.

**Position.** A connector of *Biquaternion Universe Primordial Model Massless-Traceless*. It states the
propagators, the structure of the divergences and the one-loop self-energy; it does not restate the parent's
rules, and it does not compute a cross section.

## The Propagators

$$
\bigl\langle\Xi_{0}^{a}(k)\Xi_{0}^{b}(-k)\bigr\rangle=\frac{i\delta^{ab}}{k^{2}+i\epsilon},
\qquad
\bigl\langle\tau(k)\tau(-k)\bigr\rangle=\frac{i}{k^{2}-4\mu_{s}+i\epsilon},
$$

with $a,b$ adjoint indices and $\tau$ the canonical trace. Three consequences, and each is a statement about a
pole:

- **The fifteen's pole is at $k^{2}=0$.** A fifteen can be on shell at zero invariant mass, and there is no
  threshold at $\mu_{\Xi}$ because there is no $\mu_{\Xi}$.
- **The trace's pole is at $k^{2}=4\mu_{s}$.** It is the only scalar that can be produced on shell at a
  nonzero invariant mass.
- **The two do not mix at tree level.** The mixed propagator is zero because the quadratic form is block
  diagonal; it becomes nonzero at one loop through $\lambda_{3}$.

**The gauge and fermion propagators** are the parent's, massless above $M_{\mathrm{VR}}$, and are not restated.

## The Vertices That Matter

The vertex list is the parent's seven types. Three of them are the ones this article uses:

- **$\Xi\Xi\Xi\Xi$** from rows $6$–$9$: four-point, momentum-independent, with the index structure of the four
  quartics. This is the vertex that closes the one-loop scalar self-energy.
- **$A\Xi\Xi$ and $AA\Xi\Xi$** from row $3$: derivative and non-derivative pieces. These give the gauge
  contribution to the self-energy.
- **$\bar\xi\xi\Xi$** from rows $10$ and $11$: the fermion loop's coupling, with $\Xi_{0}$ in row $10$ and the
  trace in row $11$.

## The Infrared Structure

**Soft divergences.** A fifteen emitted with $k\to0$ gives a propagator $1/k^{2}$ and a vertex that does not
vanish at $k=0$ for the non-derivative quartics. So every amplitude with an internal or emitted fifteen has a
soft divergence, and the divergent part is proportional to the tree amplitude with the fifteen replaced by a
soft one — the standard universal structure.

**Collinear divergences.** A massless fifteen emitted parallel to a massless fermion or another fifteen gives a
collinear pole. The residues are the splitting functions of the theory, and they are the parent's because the
vertices are.

**Which cross sections are finite.** Only infrared-safe ones: an observable that is insensitive to a soft
emission and to a collinear splitting has a finite perturbative expansion. A partonic cross section with
isolated massless scalars in the final state is not such an observable, and its divergences are the theory's
statement that the phase has massless carriers and no scale.

**What resums them.** The long-distance part is the same object as the effective potential's logarithm: a mass
in the propagator would cut the divergences off at $k^{2}\sim m^{2}$, and the generated mass does exactly that.
So the resummation of the leading logs and the generation of the scale are one computation seen twice.

## The One-Loop Self-Energy

**The statement.** At one loop the fifteen's self-energy has four contributions: the scalar loop from
$\lambda_{1},\lambda_{2}$, the gauge loop from $g_{4}$, the fermion loop from $y$, and the trace loop from
$\lambda_{3}$. Their sum is the curvature of the one-loop effective potential at the background, and at
$\Xi=0$ it is

$$
\Pi_{ab}(0)=\frac{\partial^{2}V_{\mathrm{eff}}}{\partial\chi_{a}\partial\chi_{b}}\Big|_{0}
=\delta_{ab}\,\frac{\text{(coefficient)}}{16\pi^{2}}\,\Lambda^{2}+\dots
$$

with a quadratic divergence in the cutoff and a logarithmic piece in dimensional regularisation. The quadratic
piece is removed by the mass counterterm the case does not have — because $\mu_{\Xi}=0$ is radiatively stable —
and what survives is the logarithmic running of the quartic, not a mass.

**The check that keeps the article honest.** A mass is not generated at $\Xi=0$. The one-loop self-energy at the
origin is a constant and a logarithm, both of which are absorbed; the mass that the case talks about is the
curvature at the *minimum of the effective potential*, which is a different point and a different computation.

**The diagrams that matter for the category.** The four-point function at one loop, because it is the
coefficient's running; the two-point function in a background, because it is the effective potential's second
derivative; and the three-point function, because it is the cubic coupling that the flat direction's lifting
generates. None of them is computed here.

## The $2\to2$ Amplitude, Written

**The channels.** The quartic vertex $\Xi\Xi\Xi\Xi$ gives a four-scalar contact amplitude, and a displaced
background adds $s$-, $t$- and $u$-channel exchanges of the background's quanta. At the symmetric point only
the contact term survives, and its colour structure is fixed by the two quartic monomials: the
$(\operatorname{tr}\Xi^{2})^{2}$ term gives the $\delta_{ab}\delta_{cd}$-type contractions, and the
$\operatorname{tr}\Xi^{4}$ term gives, in addition, the contractions built on the symmetric $d_{abc}$ of
$\mathfrak{su}(4)$. Schematically,

$$
i\mathcal M_{abcd}=4\lambda_{2}\,(\delta\delta)_{\text{perm}}+4\lambda_{1}\bigl[(\delta\delta)_{\text{perm}}
+(dd)_{\text{perm}}\bigr],
$$

where "$(\delta\delta)$" stands for the three pairings of the four adjoint indices and "$(dd)$" for the same
three pairings with a $d$-tensor on each side. The important structural point is not the normalisation but the
counting: the contact amplitude sees $\lambda_{1}$ and $\lambda_{2}$ and **not** the determinant. The
direction dependence of the theory is invisible in the symmetric-point amplitude and appears only when a
background is turned on, because $\det\mathsf U_{\mathrm{dir}}$ is a property of the background and not of the fluctuations.

**The massless exchange.** At a displaced background $\bar\Xi=\phi\mathsf U_{\mathrm{dir}}$ the $t$-channel exchange of a
fifteen with mass $h_{i}\phi^{2}$ gives

$$
i\mathcal M_{t}\sim\frac{g_{\text{eff}}^{2}}{t-h_{i}^{2}\phi^{2}}\ \longrightarrow\
\frac{g_{\text{eff}}^{2}}{t}\ \text{as}\ \phi\to0 ,
$$

a pole at $t=0$. The pole is the massless exchange, and it is the difference between the case and the parent: in
the parent the same diagram has $t-\mu_{\Xi}$ and is regular at $t=0$.

**The $s$-channel and the contact term's interference.** The two contribute with opposite signs in the
forward region, and the cancellation is the standard one for a theory with a derivative-free quartic; it is
why the total cross section is finite at tree level despite the $t$-channel pole being regulated only by the
external masses. With massless external legs there are no external masses, so the cancellation is exact in the
forward direction and the amplitude is regular there.

## The Cross Section and Its Logarithm

**The tree cross section.** For $\Xi\Xi\to\Xi\Xi$ at $\sqrt s\gg\lvert t\rvert$,

$$
\frac{d\sigma}{dt}=\frac{\lvert\mathcal M\rvert^{2}}{16\pi s^{2}},\qquad
\sigma=\frac{1}{16\pi s}\int dt\,\lvert\mathcal M\rvert^{2},
$$

and the integral over $t$ runs from $-s$ to $0$. With a massless $t$-channel the integrand behaves as $1/t^{2}$
at small $\lvert t\rvert$, and the integral is logarithmically divergent at both ends of the physical region. The
divergences are the collinear ones, and they are regulated by whatever cuts off the collinear region: in
practice the loop-generated mass $h_{i}\phi_{*}^{2}$, in a regulated computation an infrared mass $\epsilon$.

**The logarithm's coefficient.** Cutting the $t$-integral at $\lvert t\rvert_{\min}=m_{\text{IR}}^{2}$ gives

$$
\sigma=\sigma_{0}\Bigl[1+\frac{g_{\text{eff}}^{2}}{16\pi^{2}}\ln\frac{s}{m_{\text{IR}}^{2}}+\dots\Bigr],
$$

with $\sigma_{0}$ the contact-term cross section. The coefficient of the logarithm is the anomalous dimension of
the four-scalar operator, and it is the same number that appears in $A$: the cross section's logarithm and the
potential's logarithm are the same running seen from two sides. That identity is worth stating because it is
the case's only consistency condition between its amplitude article and its coefficient article.

**The resummation.** The logarithm is large when $s\gg m_{\text{IR}}^{2}$, and the resummation is the standard
one: the cross section is the exponential of the integrated anomalous dimension, $\sigma\sim\sigma_{0} (s/m_{\text{IR}}^{2})^{\gamma}$
with $\gamma=g_{\text{eff}}^{2}/16\pi^{2}$. In the case $m_{\text{IR}}$ is not a
parameter but the curvature at the minimum, so the resummed cross section is a function of $\phi_{*}$ and
therefore of the direction — the one place where a cross section knows about the condensate.

## What the Article Does Not Do

It does not restate the parent's Feynman rules. It does not compute a cross section. It does not resum the
infrared, which is the effective theory's job, and it does not compute the self-energy, which is the
coefficient article's and the effective theory's. It states the propagators, the structure and the one
distinction that a reader is most likely to get wrong: a massless propagator's pole is at zero and the generated
mass is the curvature at the minimum, not a correction at the origin.

## Checks

1. No vertex is deleted; the deleted object is the fifteen's two-point term.
2. The fifteen's propagator is $i/k^{2}$ with the adjoint index; the trace's is $i/(k^{2}-4\mu_{s})$.
3. The two do not mix at tree level and mix at one loop through $\lambda_{3}$.
4. Amplitudes with a fifteen have soft and collinear divergences of the standard universal form.
5. Only infrared-safe observables have finite perturbative cross sections.
6. The one-loop self-energy at the origin is a constant plus a logarithm, not a mass.
7. The mass the case discusses is the curvature of $V_{\mathrm{eff}}$ at its minimum.

## Summary

The case's diagrams are the parent's vertices on massless fifteen-propagators and one massive trace-propagator.
That single change produces the standard infrared structure of a massless-scalar theory: soft and collinear
divergences, finite only for infrared-safe observables, and resummed by the same logarithm that generates the
scale. The one-loop self-energy at the origin is not a mass; the mass of the case is the curvature at the
minimum of the effective potential, which is the next article but one.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $a,b$ | adjoint indices of the fifteen |
| $\tau$ | the canonical trace field |
| $\Pi_{ab}$ | the fifteen's self-energy |

## Further Reading

- [The Feynman Rules of the Primordial Model](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The vertices.
- [The Diagram and the Cross Section of the Traceless-Yukawa Case](the-diagram-and-the-cross-section-of-the-traceless-yukawa-case.html). The same diagrams, one deletion over.
- [The Effective Theory of the Massless-Traceless Case](the-effective-theory-of-the-massless-traceless-case.html). The minimum and its curvature.
