# __The Box Behind the Four-Photon Vertex: Six Diagrams Contracted to One__

----> <a href="../articles_physics_simplified/the-box-behind-the-four-photon-vertex-six-diagrams-contracted-to-one_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *Diagram and the Cross Section* slot of the low-energy corner, and its question is
what the dimension-8 four-photon vertex is made of. The vertex is local, and the full theory's amplitude is a loop
of four photons on a fermion line. The article asks how many diagrams the loop has, and how they become one vertex.

**The claim.** The four-photon amplitude at one loop is six box diagrams, the six orderings of the four photons
around the fermion loop modulo cyclic rotations. At momenta small compared with $m_e$ each propagator contracts to
$1/m_e$, the six sums to the two dimension-8 invariants, and the six diagrams become the one local vertex with the
matched coefficients.

**The answer.**

$$
\boxed{\;
N_{\mathrm{box}}=\frac{4!}{4}=6,
\qquad
\mathcal M_{4\gamma}\xrightarrow[p\ll m_e]{}\mathcal M_{\mathrm{local}}
=\frac{(2\pi\alpha_u)^{2}}{90m_e^{4}}(F^{2})^{2}+\frac{7(2\pi\alpha_u)^{2}}{360m_e^{4}}(F\tilde F)^{2}
\;}
$$

**What this article is not.** It is not the box's full kinematic evaluation, which is the light-by-light article's;
it is not the matching's statement, which the previous article carries; and it is not a claim that the six diagrams
are separately gauge invariant. It is the count, the contraction and the vertex.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Standing.** The charge is $e$, the mass $m_e=1.67\times10^{-23}$, and the loop is the fermion box. The six diagrams are the
cyclic orderings; the reversal is the charge conjugate and is not counted. The coefficients are the matching's,
$(2\pi\alpha_u)^{2}/(90m_e^{4})$ and $7(2\pi\alpha_u)^{2}/(360m_e^{4})$.

## The Diagram and the Cross Section

The six diagrams are the orderings, and their sum is the amplitude.

**The count.** Four photons attach to the loop in $4!=24$ ordered ways. A cyclic rotation of the four attachments
gives the same diagram, and there are four rotations, so the distinct diagrams are $24/4=6$. The reversal of the
loop's orientation is the charge conjugate diagram and gives the same amplitude, so it is not counted separately.

**The propagators.** Each of the four segments of the loop carries a fermion propagator $1/(i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m_e)$, and at low
external momentum each is $1/m_e$ up to the external momenta's insertions. The loop's measure and the four vertices
give $(2\pi\alpha_u)^{2}/m_e^{4}$ times the spinor structure, and the spinor structure is the four-photon invariant.

**The contraction.** The six diagrams' sum, expanded in $p/m_e$, has a leading term with no derivatives: the
dimension-8 four-photon vertex. The expansion's next term has two derivatives and is the dimension-10 correction,
which the corner omits.

**The gauge invariance.** Each diagram is not separately gauge invariant; the sum is, by the Ward identity applied
to the four external photons. The vertex's gauge invariance is therefore a property of the sum, and the article
states it because it is the reason the six must be contracted together and not one at a time.

**The two invariants.** The sum decomposes into $(F^{2})^{2}$ and $(F\tilde F)^{2}$, and the two coefficients are
the parity-even and parity-odd parts of the six diagrams' sum. The decomposition is the matching's output, and the
previous article quotes it.

**The six's redundancy.** The six diagrams are not six independent amplitudes: the Ward identity relates them, and
the two invariants are the two independent structures. The article states the redundancy because "six diagrams to
one vertex" is a counting statement and not a claim of six independent vertices.

## The Effective Theory

The vertex is the effective theory's operator, and the box is its derivation.

**The operator's dimension.** The four-photon vertex has dimension 8, and its coefficient has dimension $-4$. The
box's loop gives $(2\pi\alpha_u)^{2}$, and the four propagators give $1/m_e^{4}$: the two powers match, and the matching is
the statement that they are the same number.

**The vertex's locality.** The box is non-local at momenta of order $m_e$, and the effective vertex is local. The
contraction is the statement that at $p\ll m_e$ the non-locality is a series in $p/m_e$, and the leading term is
local. The article states the locality because it is the effective theory's premise.

**The absent imaginary part.** A local operator with real coefficients has no imaginary part. The box's amplitude is
real below the pair threshold and acquires an imaginary part only when the loop's fermion pair can go on shell,
$\sqrt{s}\ge2m_e$, which for two photons of energy $\omega$ at angle $\theta$ means
$2\omega^{2}(1-\cos\theta)\ge(2m_e)^{2}$. Below that energy the contact term reproduces the box, imaginary part
included because both are zero; above it the box has an absorptive part the contact term cannot carry, and the
effective description stops. The threshold is $\omega=m_e$, which is why the corner's cutoff is the positron
threshold and not a scale of its own choosing.

**The vertex's use.** The local vertex gives the low-energy light-by-light amplitude, the photon gas's correction and
the Casimir correction. Each use is the vertex's, and each carries the $(p/m_e)^{4}$ error of the contraction's
truncation.

**The six's role in the error.** The contraction's error is the next term of the six diagrams' expansion, and it is
$(p/m_e)^{2}$ relative to the leading term — i.e. $(p/m_e)^{4}$ relative to the Maxwell term. The six's expansion is
therefore the corner's error's origin, and the article states it.

**The check.** The six diagrams' sum at low momentum equals the two-invariant vertex with the matched coefficients,
and the equality is the check that the count and the contraction are right.

## The Regulator and the Subtraction

The box is finite, and its subtraction is the matching's alone.

**The finiteness.** The four-photon amplitude is finite by gauge invariance: the divergences cancel among the six
diagrams and the Ward identity. No counterterm is needed, and the vertex's coefficient is a finite number.

**The regulator.** The loop is regulated by any gauge-invariant scheme, and the result is scheme-independent. The
article states the independence because the six diagrams' sum is the physical amplitude.

**The subtraction.** The matching at $m_e$ is the only subtraction, and it fixes the coefficients. The box's
ultraviolet region is not subtracted; it is matched.

**The check.** The effective theory's light-by-light amplitude at low momentum equals the box's, and the equality's
accuracy is the contraction's truncation.

## The Chain

The chain from the density to the six diagrams has three links, and the third is the contraction.

**The density.** Maxwell plus Dirac. The loop is the Dirac field's, and the four vertices are the minimal coupling's.

**The amplitude.** The six cyclic orderings, each a product of four fermion propagators and four vertex factors. The
link is the box's, and it is exact in $2\pi\alpha_u$.

**The contraction.** At $p\ll m_e$ each propagator is $1/m_e$, and the six become the two invariants with the
matched coefficients. The link is the effective vertex, and its error is the expansion's next term.

**The chain's lesson.** The loop's exact amplitude and the effective vertex are the same object at two scales, and
the matching is the link between them. The article states the chain because the six diagrams are the amplitude's,
and the vertex is the matching's.

## The Applications

The box and its vertex are applied in the low-energy photon physics.

**The light-by-light scattering.** The box is the amplitude, and the vertex is its low-momentum limit. The
application is the scattering's, and the measurement at low momentum tests the six diagrams' sum.

**The photon gas.** The vertex's $(F^{2})^{2}$ coefficient gives the Stefan–Boltzmann correction, and the
application is the thermodynamics'.

**The Casimir effect.** The vertex gives the Casimir pressure's correction, and the application is the boundary
condition's.

**The birefringence.** The vertex's $(F\tilde F)^{2}$ coefficient gives the vacuum's birefringence, and the
application is the magnet's.

**The six's experimental signature.** The six diagrams' interference with the tree-level amplitude is the
light-by-light cross section's shape, and the shape is the six's. The application is the cross section's, and the
article states it because the six are observable as a sum and not individually.

## Fields, Representations and Admissible Terms

**The six diagrams' external legs.** Four photons, one closed fermion line, and the photon attachments distributed
over the line in the six distinct ways that leave the line closed. The count is the number of ways to place four
vertices on a line with the ordering fixed, up to the line's reversal.

**What the six have in common.** Each is a box or a crossed box with four photon legs, and each has the same
dimension: the coefficient carries $1/m_e^{4}$ and two powers of $e^{2}$. The six differ in the momentum routing and
in the spinor structure, and they agree in dimension and order.

**Why they contract to one operator.** At momenta small compared with $m_e$ each diagram's amplitude is a polynomial
in the external momenta, and the polynomial's leading term is the same for all six after the routing is summed. The
sum's leading term is a single local operator's matrix element, and the operator is the four-photon one.

**What the terms beyond the leading one are.** The polynomial's next terms are dimension-10 operators, and they are
suppressed by $(p/m_e)^{2}$. The contraction to one is therefore exact at dimension 8 and approximate beyond it, which
is the same truncation the effective theory states.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation to a heavy fermion.** Raising the fermion's mass scales every coefficient by $1/M^{4}$ and leaves
the six diagrams' structure unchanged. The deformation shows the coefficient's mass dependence is a pure power, which
is why the operator's dimension is readable from the coefficient's units.

**The deformation to a light fermion.** Lowering the mass below the external momenta breaks the contraction: the
box's amplitude is no longer polynomial and the operator expansion fails. The deformation's boundary is the
pair-production threshold, and the effective theory's validity is stated as $p\ll m_e$ for that reason.

**The branch with two fermion species.** Two species give the same six diagrams per species and a coefficient that is
the sum over species of $Q_f^{4}$. The branch is the one the fourth power in $b$'s analogue records, and it is the
corner's only dependence on the fermion content at this order.

**The branch not taken.** One could keep the exact box's momentum dependence and not contract it, which gives the
full light-by-light amplitude at one loop. The branch is the corpus's exact-article content, and the corner's
contribution is the local limit that the effective theory needs.

**The routing's sum.** The six diagrams differ by where the four photons attach on the fermion line, and the sum over
routings is the sum over permutations divided by the line's symmetry. The sum is what makes the amplitude symmetric
in the four photons, as the operator it contracts to requires.

**The spinor trace.** Each diagram's numerator is a trace of four $\gamma$ matrices with the external polarisations,
and the trace's leading term in the external momenta is the same for all six. The trace is why the contraction works:
the leading term is a constant in the momenta and therefore a local operator.

**The amplitude's gauge invariance.** The sum over the six satisfies the Ward identity in each photon's momentum, and
the identity is what forces the amplitude's leading term to be expressible in $F_{\imath\jmath}$ alone. Gauge invariance is
therefore the reason the contracted operator exists at all.

**The six-diagram count, stated as arithmetic.** Four photon attachments on one fermion line with the line closed:
the attachments' cyclic orderings number $(4-1)!/2=3$, and each ordering has two routings of the fermion momentum,
giving six. The count is a symmetry factor's, and it is the same count the low-energy corner's box article records.

**The coefficient's two names.** The sum of the six is often written as a single Feynman parameter integral, and
its low-momentum limit is the local operator. The two names are the same object, and the contraction is the
statement that the integral's leading term is a polynomial.
## Checks

1. The count. $4!/4=6$.
2. The reversal. The charge conjugate, not counted.
3. The propagators. $1/m_e$ each at low momentum.
4. The dimension. 8; coefficient dimension $-4$.
5. The loop. One, $(2\pi\alpha_u)^{2}$.
6. The invariants. $(F^{2})^{2}$, $(F\tilde F)^{2}$.
7. The coefficients. $(2\pi\alpha_u)^{2}/(90m_e^{4})$, $7(2\pi\alpha_u)^{2}/(360m_e^{4})$.
8. The gauge invariance. Of the sum, by the Ward identity.
9. The contraction. The leading term of the $p/m_e$ expansion.
10. The next term. Dimension 10, omitted.
11. The error. $(p/m_e)^{2}$ relative to the vertex; $(p/m_e)^{4}$ to Maxwell.
12. The finiteness. No counterterm.
13. The scheme. Independent.
14. The locality. The vertex is local; the box is not.
15. The observable. The six as a sum; real below $\sqrt{s}=2m_e$, where the contact term reproduces it, and
absorptive above, where it does not.

## Summary

The four-photon amplitude is six box diagrams, the cyclic orderings of four photons on a fermion loop. At low
momentum the six contract to the two dimension-8 invariants with the matched coefficients, and the contraction's
truncation is the corner's $(p/m_e)^{4}$.

| quantity | value |
|---|---|
| diagrams | $6=4!/4$ |
| propagators | $1/m_e$ each |
| vertex's dimension | 8 |
| loop order | one |
| invariants | $(F^{2})^{2}$, $(F\tilde F)^{2}$ |
| error | $(p/m_e)^{4}$ |

The article's point is that the effective vertex is the six diagrams' low-momentum sum, and that the six are one
amplitude because the Ward identity relates them.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N_{\mathrm{box}}$ | the number of box diagrams, $6$ |
| $\mathcal M_{4\gamma}$ | the four-photon amplitude |
| $\mathcal M_{\mathrm{local}}$ | its low-momentum vertex |
| $c_1,c_2$ | the two coefficients |
| $F\tilde F$ | the pseudoscalar invariant |

## Further Reading

- [Matching the Electron Out](matching-the-electron-out-the-wilson-coefficients-at-inverse-m.html). The coefficients the six produce.
- [Dimension-Six Four-Fermion Operators](dimension-six-four-fermion-operators-allowed-f-cubed-forbidden.html). Why the vertex starts at dimension 8.
- [The Deleted $F^4$ Tower](the-deleted-f-four-tower-euler-heisenberg-as-the-only-piece-the-classical-limit-removes.html). The box's low-momentum piece.
- [The Photon Gas at Dimension Eight](the-photon-gas-at-dimension-eight-alpha-squared-t-over-m-e-to-the-fourth-and-the-casimir-coefficient.html). The vertex's thermodynamics.
- [The Free Regulator, the Vacuum Energy and the Casimir Difference](the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html). The vertex's boundary effect.
- [The Effective Theory](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html). The construction in general.
