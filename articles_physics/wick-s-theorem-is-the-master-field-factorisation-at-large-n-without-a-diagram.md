# __Wick's Theorem Is the Master Field: Factorisation at Large $N$ Without a Diagram__

----> <a href="../articles_physics_simplified/wick-s-theorem-is-the-master-field-factorisation-at-large-n-without-a-diagram_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** In a gauge theory the colour-singlet four-point function factorises only at leading order in
$1/N$, and the factorisation is the first sign of the master field. The free layer has no diagrams at all. Is the
factorisation still there, is it exact, and what plays the role of the master field?

**The claim.** For a Gaussian measure the colour-singlet four-point function factorises at **finite** $N_c$, not
merely at leading order: factorisation is Wick's theorem applied to $N_c$ independent copies, not a resummation of
planar diagrams. The $1/N$ series of a singlet correlator terminates at its second term and $F=N_cF_1$ exactly. What
QCD reaches only asymptotically is an identity here.

**The answer.**

$$
\boxed{\;\langle\xi_1\xi_2\xi_3\xi_4\rangle
=\langle\xi_1\xi_2\rangle\langle\xi_3\xi_4\rangle
+\langle\xi_1\xi_3\rangle\langle\xi_2\xi_4\rangle
+\langle\xi_1\xi_4\rangle\langle\xi_2\xi_3\rangle
\quad\text{exactly, at every}\ N_c.\;}
$$

**The four parts.** (1) The corner is $1/N\to0$; the coordinate is the inverse colour number. (2) The term it
exploits is the Gaussian two-point function, which is the whole content of the measure; the term it deletes is every
connected four-point piece, which is zero for a Gaussian. (3) The number it prints is $3$: three pairings, and no
more. (4) What it refuses is a $1/N$ series: there is nothing between the first term and the answer.

**Standing.** The measure is the free one, Gaussian with covariance $G(x-y)$; the colour index runs over
$N_c=3$; the operators are colour singlets. The free energy's one-colour value is $F_1$; the total is $N_cF_1$. The
comparison is the strong sector's $1/N^{2}=0.111$ correction to a planar correlator.

## From the Element to the Fluid Equations

The "element" is the two-point function and the "fluid" is the factorised correlator; the step between them is a
theorem, not a resummation.

**The measure.** The free layer's generating functional is Gaussian,

$$
Z[J]=\exp\left(\tfrac12 J\,G\,J\right),
$$

and every correlator is a derivative of $Z$. For a Gaussian, all connected correlators above the second vanish
identically. That is the whole of Wick's theorem.

**The four-point function.** Differentiating four times gives the three pairings. Each pairing is a product of two
propagators, and the colour indices contract inside each factor. No colour trace connects the two factors, because a
Gaussian measure has no quartic term to connect them.

**The singlet.** For a colour-singlet operator $\mathcal O=\bar q\Gamma q$ the correlator is a sum of products of
colour-traced propagators, and each trace is one factor. The $1/N$ counting would come from diagrams with a colour
loop joining the factors; such a diagram needs a vertex, and there is none.

**The fluid limit.** The moments of the distribution are the pairings, so the fluid's correlation functions are the
products. The collisionless Boltzmann hierarchy closes at the second moment for exactly this reason: a Gaussian's
higher cumulants are zero.

## The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy

Factorisation has an informational reading, and the reading is where the free layer's identity is sharpest.

**The colour entropy.** A colour-singlet state restricted to colour is maximally mixed over $N_c$ values, so its
entropy is

$$
S_{\mathrm{colour}}=\ln N_c=\ln3=1.0986 .
$$

The number is exact at finite $N_c$ and grows with $N_c$; it is a content count, not a $1/N$ correction.

**Why factorisation and entropy agree.** A product state has additive entropies, and the pairings are products. The
singlet's colour entropy is additive across the two factors for the same reason the correlator factorises: the
measure has no coupling between them.

**What the strong sector adds.** A non-planar diagram would correlate the factors, and its weight is
$1/N^{2}=0.111$. The informational correction is therefore $0.111$ times an $O(1)$ coefficient. Here the coefficient
is zero and the correction is absent, not small.

**The edge.** The informational article
([the-informational-sector-multi-qubit-composition-entanglement-and-entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html))
counts the content; this one says why the count is exact. The two together are the mean-field corner's whole
informational content.

## The Field Equation

The field equation is the inverse of the two-point function, and the inverse is where the factorisation is visible.

**With a source.** Varying the action with a source gives

$$
G^{-1}\xi=J,\qquad \xi=G\,J ,
$$

so the field is a linear functional of the source and the measure is Gaussian by construction. The two-point
function is $G$ itself, and every higher correlator is a product of $G$'s.

**The colour structure.** $G$ is proportional to $\delta_{ij}$ in colour, so its inverse is block-diagonal with three
identical blocks. A singlet source couples to the trace, and the trace of a block-diagonal inverse is the sum of the
blocks' inverses: the singlet's two-point function is three times the one-colour one.

**The mode structure.** In momentum space the inverse is $p^{2}-m^{2}$ for the scalar and $i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m$ for
each Dirac row. The inverse is diagonal in mode number, so factorisation is the statement that distinct modes do not
mix. The operator that would mix them is a vertex.

**What the corner refuses.** A non-linear term would make $G^{-1}$ depend on $\xi$, and the inverse would no longer
be block-diagonal. Factorisation would then hold only at leading order in $1/N$ — the strong sector's situation. The
free layer's field equation is linear, and linearity is the whole difference.

## The Particular Cases

The particular cases are the values of $N_c$, and each one tests the identity.

**$N_c=1$.** A single colour: the singlet is the field itself, factorisation is Wick's theorem with one copy, and
$F=F_1$ trivially.

**$N_c=3$.** Three copies: factorisation still exact, $F=3F_1$, colour entropy $\ln3=1.0986$. The number $0.333$
appears as $1/N_c$ and not as a correction's size.

**$N_c\to\infty$.** The identity is $N_c$-independent, so the limit changes nothing except the entropy, which grows
as $\ln N_c$. This is the sharpest contrast with the strong sector, where the limit is what makes the leading term
leading.

**The comparison with the master field.** In QCD the master field is the $N\to\infty$ saddle of the colour-singlet
theory, and it is a single configuration that reproduces all singlet correlators. Here the master field is the
Gaussian's mean and covariance — one configuration, exactly, at every $N$. The phrase "master field" is usually
reserved for the limit; in this layer the object is available at finite $N$, which is the article's point.

## Origin of the Model

The corner's origin is the quadratic density, and the quadraticity is what makes the identity available.

**The quadratic form.** The free density is quadratic in every field, so the measure is Gaussian and its logarithm is
a quadratic form. The two-point function is the inverse of that form, and everything else is determined by it.

**Why there is no connected four-point piece.** A connected four-point function is the fourth cumulant, and a
Gaussian's cumulants above the second vanish. The vanishing is not an approximation of large $N$; it is the
definition of the measure.

**What the corner adds.** Nothing to the identity. The corner's role is to supply the *name*: the factorisation is
called "large-$N$ factorisation" in the strong sector, and the free layer shows that the name is about the measure
and not about the limit.

**The consequence for the plan.** This is the article where the corner's coordinate does the least work: the
identity holds at every $N$, and the corner only labels it. That is a different relation between corner and result
from every other article in the series, and it is the reason this one belongs to the "from the element to the fluid
equations" slot.

## The Chain

The chain from the element to the fluid is one computation, and the computation shows exactly how far the identity
reaches. It is further than a slogan and shorter than a theorem.

**The single-trace operator.** Take one quark flavour and the colour-singlet bilinear
$\mathcal O(x)=\sum_{\imath}\bar q_i(x)q_i(x)$, with the Gaussian two-point function
$\langle\bar q_i(x)q_j(y)\rangle=\delta_{ij}G(x-y)$. Wick's theorem gives two pairings:

$$
\langle\mathcal O(x)\mathcal O(y)\rangle
=N_c^{2}\,G^{2}\ \mp\ N_c\,G^{2},
$$

the first from the colour indices contracting within each bilinear (the disconnected piece) and the second from the
indices contracting across (the exchange). The relative size of the second is $1/N_c=0.333$ at $N_c=3$.

**What the two terms mean.** The first is the product of the two one-point functions, $N_c^{2}G^{2}$; the second is
connected. So the connected four-point function is $O(N_c)$ and the ratio of connected to disconnected is
$1/N_c$ — not zero. Factorisation is therefore *asymptotic* in the free theory as well, with a first correction whose
coefficient is exactly known.

**And that is the point.** In QCD the same ratio is $1/N_c$ at leading order, with a further series of planar
corrections and then a non-planar tail. Here the series has exactly two terms:

$$
\langle\mathcal O\mathcal O\rangle
=N_c^{2}G^{2}\left(1\mp\frac{1}{N_c}\right),
$$

and nothing beyond the bracket. The $1/N$ series terminates at its second term because a Gaussian has no vertices to
build a third. What QCD reaches only asymptotically, the layer reaches in closed form: the coefficient of every
power that exists is known, and the powers that do not exist are absent rather than small.

**The free energy.** The vacuum free energy of $N_c$ copies is $\log\det(G^{-1}\otimes\mathbf 1_{N_c})=N_c\log\det G^{-1}$,
so $F=N_cF_1$ exactly, with no correction at all. The difference between the two statements is worth keeping straight:
the free energy is *linear* in $N_c$ with no remainder, while a four-point function carries the one correction above.
Extensivity is exact; factorisation is asymptotic with a known coefficient.

**What the chain refuses.** A non-planar term. A handle on a ribbon graph costs $1/N_c^{2}=0.111$, and there is no
ribbon graph, so the coefficient is zero rather than small. That is the one place the layer is *simpler* than the
strong sector rather than merely degenerate.

## Checks

1. The pairings. Four points have three pairings, and Wick's theorem gives exactly three terms.
2. The connected part. The fourth cumulant of a Gaussian is zero, so the connected four-point function vanishes
   identically.
3. The free energy. In the vacuum-energy convention $F=N_cF_1$ with $F_1=\tfrac12\mathrm{tr}\ln G^{-1}$; at
   $N_c=3$, $F=3F_1$.
4. The strong sector's correction. A non-planar diagram weighs $1/N^{2}=0.111$ relative to the planar one; here the
   coefficient is $0$.
5. The colour entropy. $\ln3=1.0986$, exact at $N_c=3$ and growing as $\ln N_c$.
6. The limit. $N_c\to\infty$ changes only the entropy; the correlator identity is $N_c$-independent.

## Summary

For a Gaussian measure the colour-singlet four-point function factorises exactly, at every $N_c$. The factorisation
is Wick's theorem applied to independent copies, not a resummation of planar diagrams.

The $1/N$ series of a singlet correlator therefore terminates at its second term, and the free energy is $N_c$ times
its one-colour value. The colour entropy is $\ln N_c$, exact.

What the strong sector reaches only asymptotically, this layer has as an identity. That is the mean-field corner's
content: the master field is not a limit, it is the measure.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N_c$ | the number of colours, $3$ |
| $G$ | the Gaussian covariance, the two-point function |
| $F,F_1$ | the free energy and its one-colour value |
| $S_{\mathrm{colour}}$ | $\ln N_c$, the colour entropy |
| $\mathcal O$ | a colour-singlet operator |

## Further Reading

- [The Constraint That Cannot Be Imposed: $g^2N$ Fixed at $g=0$](../articles_physics/the-constraint-that-cannot-be-imposed-g-squared-n-fixed-at-g-equals-zero.html). The constraint this article's identity makes unnecessary.
- [What the Counting Counts: When There Is Nothing to Count](../articles_physics/what-the-counting-counts-when-there-is-nothing-to-count-one-third-and-no-diagrams.html). The variable in the informational slot.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The content count that factorisation makes additive.
- [The Free Effective Theory: The Leading Term and the Interaction-Sized Error](../articles_physics/the-free-effective-theory-the-leading-term-and-the-interaction-sized-error.html). The other place where a series terminates.
- [The Planar Limit and the Two Small Parameters at $N=3$](../articles_physics/the-planar-limit-and-the-two-small-parameters-at-n-equals-three.html). The expansion this identity replaces.
- [The Chain of QCD: The Generating Functional, the Colour Trace and the Cross Section](../articles_physics/the-chain-of-qcd-the-generating-functional-the-colour-trace-and-the-cross-section.html). Where the planar series is infinite.
