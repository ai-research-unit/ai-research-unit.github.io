# __The Scalar Loop: What a Second Matter Carrier Adds to the Photon__

----> <a href="../articles_physics_simplified/the-scalar-loop-what-a-second-matter-carrier-adds-to-the-photon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The scalar loop adds $-\tfrac13$ where the fermion adds $-\tfrac43$, its seagull is required for transversality, and the only thing it changes about the photon is the **coefficient** of the transverse structure. The tensor structure, the transversality, the counterterm and the renormalisability are unchanged.

**Why the scalar needs its own article.** Because its loop is the one place where the model differs from QED in a way a reader can compute in an afternoon. The fermion's loop is standard; the scalar's is the same diagram with a different vertex and an extra contact term, and the comparison is the article's content.

**Why the seagull is the article's real subject.** Because it is the term a reader forgets. A scalar loop computed with the three-point vertex alone is not transverse and not gauge-invariant; the seagull's contribution is what restores both. The article shows the cancellation explicitly, because 5.1 uses it and 6.3's coefficients depend on it.

**What the article does not do.** It does not recompute the fermion's loop (5.1 does), and it does not compute the scalar's self-energy (the corpus's scalar articles do). It isolates the scalar's contribution to $\Pi^{\mu\nu}$ and states what it adds.

**Standing.** The rules of 4.2, dimensional regularisation.

## The Bubble

**The diagram.** A photon splits into a scalar–antiscalar pair, which recombines. The loop carries two three-point vertices and two scalar propagators.

**The value.**

$$
i\Pi^{\mu\nu}_{\text{bubble}}(k)=q^{2}\int\frac{\mathrm{d}^{4}p}{(2\pi)^{4}}\frac{(2p+k)^{\mu}(2p+k)^{\nu}}{(p^{2}-m_0^{2})((p+k)^{2}-m_0^{2})} ,
$$

with the loop sign $+1$ and the vertex factor $(-iq)^{2}=-q^{2}$ giving the overall $+q^{2}$ after the sign.

**The tensor structure.** The numerator's $(2p+k)^{\mu}(2p+k)^{\nu}$ is not transverse by itself. Contracting with $k_\mu$ gives $k\cdot(2p+k)(2p+k)^{\nu}$, and the integral of that is nonzero. So the bubble alone violates the Ward identity, and something must restore it.

**Why the violation is not a mistake.** It is the expected consequence of a momentum-dependent vertex. The fermion's vertex has no momentum dependence, so its loop is automatically transverse; the scalar's has, so its loop is not. The difference is structural, and the seagull is the structure that repairs it.

## The Seagull

**The term.** The second-order part of the covariant derivative's square:

$$
i\Pi^{\mu\nu}_{\text{seagull}}=2iq^{2}g^{\mu\nu}\int\frac{\mathrm{d}^{4}p}{(2\pi)^{4}}\frac{1}{p^{2}-m_0^{2}} .
$$

**Why the coefficient is $2iq^{2}$.** The expansion of $(\tilde\nabla+\frac{2\pi iq}{h}\tilde A)^{2}$ gives a cross term $2\times\frac{2\pi iq}{h}\tilde A\tilde\nabla$ and a square term $(\frac{2\pi iq}{h})^{2}\tilde A^{2}$. The square term's coefficient is the seagull's, and the $2$ is the binomial's.

**Why it is a tadpole.** The seagull has one loop and no external momentum dependence: it is a closed scalar loop with two photon legs at one point. Its integral is the scalar's tadpole, and it is quadratically divergent.

**Why a tadpole is allowed here.** Because the scalar is massive and the tadpole is a mass renormalisation of the photon — except that the photon's mass is protected by transversality, and the seagull's tadpole is exactly the term that cancels the bubble's longitudinal part. The two divergences combine into a transverse one.

## The Cancellation

**The statement.** $k_\mu\bigl(\Pi^{\mu\nu}_{\text{bubble}}+\Pi^{\mu\nu}_{\text{seagull}}\bigr)=0$.

**The mechanism.** The bubble's longitudinal part is proportional to $(p+k)^{2}-p^{2}$ in the numerator, which cancels one of the denominators. The remaining integral is the tadpole, and the seagull's coefficient is exactly what cancels it:

$$
k_\mu\Pi^{\mu\nu}_{\text{bubble}}=\frac{q^{2}}{2}\times(\text{tadpole})=-k_\mu\Pi^{\mu\nu}_{\text{seagull}} .
$$

**Why the factor $\tfrac12$ appears.** It is the scalar bubble's symmetry factor. The two propagators in the loop are identical, and exchanging them gives the same diagram; the $\tfrac12$ is the automorphism. A reader who forgets it finds that the cancellation fails by a factor of two — which is 4.2's warning in action.

**What the cancellation establishes.** That the seagull is not optional. Without it the scalar's contribution is not transverse, the Ward identity fails, and the photon's mass counterterm would be required. The seagull's necessity is this article's central result.

## The Coefficient

**The transverse part.** After the cancellation, the sum is proportional to $k^{\mu}k^{\nu}-k^{2}g^{\mu\nu}$, and the coefficient is

$$
\Pi^{\mu\nu}_{\text{scalar}}(k)=\frac{q^{2}}{2\pi^{2}}\bigl(k^{\mu}k^{\nu}-k^{2}g^{\mu\nu}\bigr)\Bigl(-\frac{1}{3}\Bigr)\ln\frac{\Lambda^{2}}{m_0^{2}}+\cdots
$$

**Why $-\tfrac13$ and not $+\tfrac13$.** The loop sign is $+1$ and the trace factor is $+1$, so the sign is positive in the product; but the transverse projection's coefficient carries a minus from the integral's tensor algebra. The net is $-\tfrac13$, which is the same sign as the fermion's $-\tfrac43$. The two add.

**Why the ratio is one quarter.** The fermion's $-\tfrac43$ against the scalar's $-\tfrac13$ is $4:1$, and the four is the Dirac trace's four components. The scalar loop is the fermion loop with the spin sum replaced by one.

**Why the mass appears only in the log.** The coefficient is mass-independent; the mass sets the threshold's position and the finite part, not the divergence. The divergence is a short-distance effect, and short distances do not know the mass.

## What the Scalar Changes and What It Does Not

**The changes.**

| property | fermion alone | with the scalar |
|---|---|---|
| coefficient | $-\tfrac43$ | $-\tfrac53$ |
| threshold | $4m_{1/2}^{2}$ | also $4m_0^{2}$ |
| $\beta$ coefficient | $\tfrac43$ | $\tfrac53$ |

**The non-changes.**

| property | statement |
|---|---|
| tensor structure | $k^{\mu}k^{\nu}-k^{2}g^{\mu\nu}$, unchanged |
| transversality | by the Ward identity, unchanged |
| counterterm | $\delta Z_A$ only, unchanged |
| renormalisability | unchanged |
| photon mass | still protected |

**Why the non-changes are the article's point.** A second carrier changes a *number* and no *structure*. The model with three carriers is the model with two carriers plus a coefficient; the category does not have to re-derive the photon's properties because the scalar joined. That is the meaning of "a second matter carrier adds to the photon" and not "changes the photon".

**What would change the structure.** A second carrier with a different tensor structure — a spin-1 charged field, say — would add a different projector and could change the transversality's mechanism. The scalar does not, because its vertex's momentum dependence is the minimal one.

## The Threshold

**The position.** The scalar bubble has a branch point at $k^{2}=4m_0^{2}$, the pair-production threshold. Below it the log is real; above it the log has an imaginary part, and the imaginary part is the pair-production rate.

**Why the imaginary part is physical.** By the optical theorem, the imaginary part of the vacuum polarisation is the total cross section for the photon to produce scalars. The imaginary part's onset at $4m_0^{2}$ is the statement that the photon cannot produce a scalar pair below twice the scalar's mass.

**Why the threshold matters for 6.2.** The running's staircase has one tread per threshold, and the scalar's tread begins at $4m_0^{2}$. The two thresholds — the fermion's and the scalar's — are the two steps, and 6.2's three-tread staircase is their consequence.

**What the threshold does not do.** It does not change the coefficient. The coefficient is fixed at short distances, and the threshold is a long-distance feature. The distinction between the coefficient and the threshold is the distinction between the divergence and the finite part, and it is the article's last separation.

## The Symmetry Factor's Arithmetic

**The factor's origin.** The two scalar propagators in the bubble are identical fields, and exchanging them maps the diagram to itself. The automorphism group is $\mathbb{Z}_2$, and the factor is $1/2$.

**The fermion's contrast.** The fermion's two propagators carry spinor indices, and the exchange is accompanied by a transposition in the spinor space. The transposition is not a symmetry of the traceless part, and the factor is one.

**The consequence.** The scalar's bubble is half the naive value, and the seagull's cancellation's factor of two is the correction. A reader who omits the $\tfrac12$ finds a mismatch of exactly two, and 4.2's warning is the diagnosis.

**The check.** The summed result's transversality is the check: with the correct factor, $k_\mu(\Pi_{\text{bubble}}+\Pi_{\text{seagull}})=0$; with the wrong one, it is not. The check is exact and it is the article's sharpest test.

**The quartic's factor.** The four-scalar diagram's factor is the automorphism group's order, and for the $s$-, $t$- and $u$-channel sum the factors are one. The general rule is "divide by the automorphisms", and the rule's application is the article's procedure.

**The lesson.** Symmetry factors are not bookkeeping; they are the diagram's symmetry, and a wrong factor is a wrong physics. The scalar's bubble is the model's simplest example, and its $\tfrac12$ is the article's most quoted number.

## The Threshold in the Running

**The step.** Below $4m_0^{2}$ the scalar's loop contributes nothing to the running; above it contributes $\tfrac13$. The step is the article's second threshold.

**The width.** The step is not sharp. The imaginary part's onset is a square-root rise, and the real part's step is smoothed over a few times the threshold width. The smooth step is the exact running's shape.

**The staircase's second tread.** With both carriers active the coefficient is $\tfrac53$; between the thresholds it is the lighter carrier's contribution alone. The tread's height is the scalar's $\tfrac13$.

**The measurement.** A precision measurement of the coupling at two scales straddling $4m_0^{2}$ would see the tread. The model's prediction is the tread's height, conditional on the mass.

**The comparison.** QED's running has one tread; the model's has two. The second is the model's addition, and it is the only place the scalar's existence changes a measured quantity.

**The check.** The tread's height must equal the residue's contribution at the threshold, and it does by construction. The check is the consistency of the loop's finite part with its divergent part.

## Summary

The scalar bubble adds $-\tfrac13$ to the fermion's $-\tfrac43$, and the two add to $-\tfrac53$. The bubble alone is not transverse; the seagull, with its coefficient $2iq^{2}$ and its symmetry factor $\tfrac12$, restores transversality. The scalar changes the coefficient, the threshold and the beta function, and changes no structure. The threshold at $4m_0^{2}$ is 6.2's second step.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Pi^{\mu\nu}_{\text{bubble}}$ | the scalar's three-point loop |
| $\Pi^{\mu\nu}_{\text{seagull}}$ | the scalar's contact term |
| $m_0$ | the scalar mass |
| $\tfrac12$ | the bubble's symmetry factor |
| $4m_0^{2}$ | the pair threshold |

## Further Reading

- *Vacuum Polarisation for One Abelian Charge*, the fermion's contribution and the sum.
- *The Feynman Rules of the Model*, the symmetry factor and the sign rules.
- *The Running of the Charge and the Two Thresholds*, the coefficient's consequence.
- *Scalar Electrodynamics at Tree Level: The Seagull and the Charge Sign*, the seagull at tree level.
