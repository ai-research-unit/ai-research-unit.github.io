# __The Large-Coupling Action Above $M_{\mathrm{VR}}$: The Euclidean Weight, Sixteen Moduli and an Angle That Rotates Away__

----> <a href="../articles_physics_simplified/the-large-coupling-action-above-m-c-the-euclidean-weight-sixteen-moduli-and-an-angle-that-rotates-away_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The large-coupling corner](../articles_internal/archives/Approximations/the-large-coupling-corner-above-m-c-the-removable-angle-and-the-weight-between-ten-to-the-minus-forty-seven-and-ten-to-the-minus-two-hundred-and-two.html) names an angle, a weight and a vanishing. Which action is being continued to Euclidean signature, what is the weight's arithmetic, and why does the angle carry no physics?

**The answer.**

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

$$
\boxed{\;S_{E}=\frac{8\pi^{2}}{g_{4}^{2}}|n|=\frac{2\pi}{\alpha_{4}}|n|,\qquad n\in\mathbb{Z},\qquad e^{-2\pi/\alpha_{4}}=\begin{cases}9.0\times10^{-48}, & \alpha_{4}=0.058\\ 3.7\times10^{-203}, & \alpha_{4}=0.0135\end{cases},\qquad \theta_{4}\ \text{rotates away}.\;}
$$

Three statements, and the third is the corner's subject. The **weight** is fixed arithmetic and it spans a hundred and fifty-five orders of magnitude across the phase's window. The **moduli** number sixteen for $\mathrm{SU}(4)$, and they are what the weight multiplies. **The angle does not survive**, because the eight Weyl fields are massless and a chiral rotation therefore removes it.

**The article's thesis.** The large-coupling corner's action is the phase's action continued to Euclidean signature and restricted to a topological sector, and the sector's contribution is not small because the exponential is small: the one-instanton measure carries $(2\pi/\alpha_{4})^{2N}=(2\pi/\alpha_{4})^{8}$, and that prefactor lifts the weight by about sixteen orders of magnitude. A reader who quotes only the exponential has quoted the wrong power of the number.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, fifteen connections, eight massless Weyl fields. **Nothing below $M_{\mathrm{VR}}$ is used**, and the corner's own refusal — that no condensate supplies the mass insertions a vertex would need — is stated where it belongs, in the field-equations article.

**Position.** First article of this series: this one writes the Euclidean action and its topological sector, [the self-dual equations](the-self-dual-field-equations-above-m-c-the-bpst-transcription-and-the-sixteen-collective-coordinates.html) solve the sector, and [the gas](the-dilute-instanton-gas-above-m-c-no-condensate-a-quantised-helicity-and-a-trace-that-stays-zero.html) asks what it does to a fluid.

## The Euclidean Action and the Topological Term

The continuation, and the two terms that matter at large coupling.

$$
S_{E}=\int d^{4}x_{E}\Bigl[\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}+\tfrac14\sum_{a,\imath,\jmath}\tilde F_{a,\imath\jmath}F_{a,\imath\jmath}\,\theta_{4}\Bigr],
\qquad
\tilde F_{a,\imath\jmath}=\tfrac12\varepsilon_{\imath\jmath\kappa\lambda}F_{a,\kappa\lambda}.
$$

The first term is positive definite and the second is a total derivative, so the second cannot change the equations and can change the weight. That combination — a positive term and a topological one — is what makes a lower bound possible, and the bound is the article's next display.

The bound, and the completion of the square.

$$
\tfrac14\bigl(F\mp\tilde F\bigr)^{2}=\tfrac12F^{2}\mp\tfrac12F\tilde F\ \ge0
\qquad\Longrightarrow\qquad
S_{E}\ \ge\ \frac{8\pi^{2}}{g_{4}^{2}}|n|,
\qquad
n=\frac{1}{8\pi^{2}}\int\operatorname{tr}\bigl(F\wedge F\bigr)\in\mathbb{Z},
$$

The integrality is the topology's: $\pi_{3}(\mathrm{SU}(4))=\mathbb{Z}$, so the winding number is an integer and the bound is attained exactly on the (anti-)self-dual configurations. The $8\pi^{2}$ and not $16\pi^{2}$ is the trace's: with $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ the unit-charge configuration has $\int\operatorname{tr}(F\wedge F)=8\pi^{2}$, which is [the helicity quantum](the-dilute-instanton-gas-above-m-c-no-condensate-a-quantised-helicity-and-a-trace-that-stays-zero.html)'s $8\pi^{2}\mathbb{Z}$. The bound's saturation is what makes the sector tractable, and [the next article](the-self-dual-field-equations-above-m-c-the-bpst-transcription-and-the-sixteen-collective-coordinates.html) writes the saturating configuration.

The equality $8\pi^{2}/g_{4}^{2}=2\pi/\alpha_{4}$ is one line of algebra and it is worth checking. With $\alpha_{4}=g_{4}^{2}/4\pi$, $8\pi^{2}/g_{4}^{2}=8\pi^{2}/(4\pi\alpha_{4})=2\pi/\alpha_{4}$. **So the action's exponential is $e^{-2\pi/\alpha_{4}}$**, and the exponent is $108.3$ at $M_X$ and $466$ at $M_{P}$.

## The Weight, Its Prefactor, and the Two Ends of a Window

The one-instanton measure, at the level the corpus needs.

$$
Z_{1}\ \sim\ \Bigl(\frac{2\pi}{\alpha_{4}}\Bigr)^{2N}e^{-2\pi/\alpha_{4}}\times\bigl(\text{moduli measure}\bigr),
\qquad
2N=8\ \text{for } \mathrm{SU}(4).
$$

The prefactor is a power of the same number that appears in the exponent, and this is the standard one-instanton result: the collective-coordinate measure brings $(8\pi^{2}/g^{2})^{2N}$ and the modulus integration brings the rest. **For $\mathrm{SU}(4)$ the power is eight**, and the corpus's corner quotes the exponential alone.

The arithmetic of quoting one without the other.

| $\alpha_{4}$ | exponent $2\pi/\alpha_{4}$ | $e^{-2\pi/\alpha_{4}}$ | $(2\pi/\alpha_{4})^{8}$ | product |
|---|---|---|---|---|
| $0.058$ at $M_X$ | $108.3$ | $9.0\times10^{-48}$ | $\approx1.9\times10^{16}$ | $\approx1.7\times10^{-31}$ |
| $0.0135$ at $M_{P}$ | $466$ | $3.7\times10^{-203}$ | $\approx2.2\times10^{21}$ | $\approx8.3\times10^{-182}$ |

The prefactor is a fixed power and not a small correction. At $M_X$ it is $1.9\times10^{16}$ and at $M_P$ $2.2\times10^{21}$, so it lifts the exponential by sixteen and twenty-one orders of magnitude — enough to change the leading digits and not enough to change the verdict. So a reader who quotes $10^{-48}$ and $10^{-203}$ has quoted the exponential and not the contribution, which is $1.7\times10^{-31}$ and $8.3\times10^{-182}$; the corner's own range is a range of the exponential.

Both statements can be true and the distinction is what matters. The corner's range $10^{-47}$ to $10^{-202}$ is the range of the *exponential*, and it is the right range for the question "how small can a topological weight be"; **the contribution additionally carries the prefactor**, which is large. The article's claim is that the corner's number is the exponential and should be labelled as such.

The two ends are two evaluations and not a range of ignorance. $\alpha_{4}=0.058$ is matched at $M_X$ and $0.0135$ is computed at $M_{P}$ by [the coupling](the-primordial-coupling.html)'s running; so the weight's span is the phase's own span in energy, and it is a hundred and fifty-five orders of magnitude because the exponent is linear in $1/\alpha$ and the coupling spans a factor of four.

**The objection.** *An instanton weight of $10^{-203}$ is indistinguishable from zero, so the sector is empty.* At $M_{P}$ it is, for any practical purpose, and the article does not claim otherwise. The claim is about what the sector *is*: a topological contribution whose size is a computable function of the coupling, and whose prefactor makes it larger than the exponential by a known power. Whether it matters is a question about the observable.

## Sixteen Moduli, and What They Are

The collective coordinates of one instanton in $\mathrm{SU}(4)$.

$$
4N=16=\underbrace{4}_{\text{translations}}+\underbrace{1}_{\text{scale }\rho}+\underbrace{11}_{\text{orientations}}.
$$

The count is $4N$ and the split is $4+1+(4N-5)$, so eleven orientations for $N=4$. The orientation parameters are of two kinds and a reader who counts only one will get eight.

The embedding contributes $4N-8$ and the instanton's own rotations three. The instanton sits in an $\mathrm{SU}(2)$ subgroup, and the space of such embeddings is the coset $\mathrm{SU}(4)/(\mathrm{SU}(2)\times\mathrm{SU}(2)\times\mathrm{U}(1))$ of dimension $15-3-3-1=8$; the $\mathrm{SU}(2)$ instanton also carries its own three rotational parameters, which the embedding does not. **So $8+3=11=4N-5$**, and the sum is the orientation count.

A reader who computes the coset and stops reports eight, and the missing three are the internal rotations of the solution rather than of its embedding. The moduli space is a hyperkähler quotient of dimension $4N$, and the split above is its standard reading; the corpus quotes it and does not re-derive it.

What the moduli are for. They are the integration variables of the one-instanton measure, and the scale $\rho$ is the one that runs: the quantum theory's instanton density is $\int d\rho/\rho^{5}$ times the running coupling at $1/\rho$, so the moduli are where the renormalisation group enters the topological sector.

The scale $\rho$ and the phase's window. A large instanton probes small momenta and a small one probes large; so the integral over $\rho$ spans the phase's window and is cut off at both ends — below by $M_{\mathrm{VR}}$, where the group changes, and above by $\Lambda$, where the truncation ends. The corpus does not evaluate that integral, and the article says so rather than quoting a number.

## The Angle That Rotates Away

The mechanism, in three steps.

The angle enters only as a total derivative, $\theta_{4}\operatorname{tr}(F\wedge F)=\theta_{4}\,\mathrm{d}\,\mathrm{CS}(A)$, so it changes no equation of motion. Its only effect is a weight $e^{in\theta_{4}}$ per winding sector, i.e. a relative phase between the $|n\rangle$.

A chiral rotation of the eight Weyl fields shifts it. Under $\xi_{f}\to e^{i\alpha\gamma_{5}}\xi_{f}$ the measure shifts by the anomaly, $\theta_{4}\to\theta_{4}-2\alpha\,c_{4}$ with $c_{4}$ the anomaly coefficient, and the action is invariant under the rotation because every fermion is massless — there is no $\bar\xi\xi$ to break it.

So the angle can be set to zero by choosing $\alpha$, and it carries no physics. The statement is exact above $M_{\mathrm{VR}}$ and it fails below, where the fermions acquire masses and the rotation is no longer a symmetry.

This is the corner's "removable angle" and its content is a scope statement. A reader who expects a strong-$CP$ problem of the ordinary kind will not find one here: the phase is above $M_{\mathrm{VR}}$, the fermions are massless, and the angle is a gauge choice. The problem returns below $M_{\mathrm{VR}}$, and the corpus's silence on it there is a silence about the broken phase.

**The objection.** *If $\theta_{4}$ is removable, why does the census count it?* Because the census counts rows and $\theta_{4}$ is a row's coefficient — the term is admitted by the group and by dimension, and its removability is a statement about the *phase* and not about the ledger. A coefficient that can be rotated away is still a coefficient, and the census's job is to list it.

## Checks

1. $8\pi^{2}/g_{4}^{2}=2\pi/\alpha_{4}$ with $\alpha_{4}=g_{4}^{2}/4\pi$, so the exponential is $e^{-2\pi/\alpha_{4}}$.
2. $2\pi/0.058=108.3$ and $2\pi/0.0135=466$; $e^{-108.3}=9.0\times10^{-48}$ and $e^{-466}=3.7\times10^{-203}$.
3. $(2\pi/\alpha_{4})^{8}$ is $1.9\times10^{16}$ at $M_X$ and $2.2\times10^{21}$ at $M_{P}$, so the prefactor spans five orders of magnitude.
4. $\tfrac14(F\mp\tilde F)^{2}\ge0$ gives $S_{E}\ge(8\pi^{2}/g^{2})|n|$, saturated by (anti-)self-dual fields.
5. $\pi_{3}(\mathrm{SU}(4))=\mathbb{Z}$, so $n\in\mathbb{Z}$ and the bound is a bound in each sector.
6. $4N=16$ for $N=4$, split $4+1+11$.
7. $\theta_{4}$ enters only through $\mathrm{d}\,\mathrm{CS}$, so it changes no equation of motion.
8. The chiral rotation is a symmetry because every fermion is massless, so $\theta_{4}$ is removable above $M_{\mathrm{VR}}$.

## Summary

The large-coupling action is the phase's action in Euclidean signature, restricted to a winding sector, with $S_{E}\ge(2\pi/\alpha_{4})|n|$ and equality on self-dual fields.

The weight is $e^{-2\pi/\alpha_{4}}$ and it is only the exponential: the one-instanton measure carries $(2\pi/\alpha_{4})^{2N}=(2\pi/\alpha_{4})^{8}$, which lifts the exponential by sixteen orders of magnitude at $M_X$ and twenty-one at $M_{P}$: the contributions are $1.7\times10^{-31}$ and $8.3\times10^{-182}$. The corner's range is the exponential's range and should be labelled so.

The moduli number sixteen, four translations, one scale and eleven orientations, and the scale is where the renormalisation group enters. The angle rotates away because the fermions are massless, and that is a statement about the phase and not about the ledger.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S_{E}$ | the Euclidean action; $\ge(8\pi^{2}/g_{4}^{2})|n|$ |
| $n$ | the winding number, $\int\operatorname{tr}(F\wedge F)/16\pi^{2}\in\mathbb{Z}$ |
| $e^{-2\pi/\alpha_{4}}$ | the weight; $9.0\times10^{-48}$ and $3.7\times10^{-203}$ |
| $(2\pi/\alpha_{4})^{2N}$ | the one-instanton prefactor; power eight for $\mathrm{SU}(4)$ |
| $4N=16$ | the moduli: $4+1+11$ |
| $\theta_{4}$ | the vacuum angle, a coefficient of a total derivative, removable here |

## Further Reading

- [The Large-Coupling Corner Above $M_{\mathrm{VR}}$](../articles_internal/archives/Approximations/the-large-coupling-corner-above-m-c-the-removable-angle-and-the-weight-between-ten-to-the-minus-forty-seven-and-ten-to-the-minus-two-hundred-and-two.html). The corner and its three ingredients.
- [The Self-Dual Field Equations Above $M_{\mathrm{VR}}$](the-self-dual-field-equations-above-m-c-the-bpst-transcription-and-the-sixteen-collective-coordinates.html). The configuration that saturates the bound.
- [The Dilute Instanton Gas Above $M_{\mathrm{VR}}$](the-dilute-instanton-gas-above-m-c-no-condensate-a-quantised-helicity-and-a-trace-that-stays-zero.html). What the sector offers a fluid.
- [The $\mathrm{SU}(4)$ Instanton](the-su4-instanton-a-matrix-transcription-outside-the-algebra.html). The matrix transcription and the norm's obstruction.
- [The Primordial Coupling](the-primordial-coupling.html). $\alpha_{4}$ at the two ends of the weight's span.
- [Instantons and Solitons in Biquaternionic Form](instantons-and-solitons-in-biquaternionic-form.html). The corpus's wider treatment.
