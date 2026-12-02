# __Vacuum Polarisation for One Abelian Charge__

----> <a href="../articles_physics_simplified/vacuum-polarisation-for-one-abelian-charge_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Two matter carriers and one charge give a photon self-energy whose transverse coefficient is $-\tfrac53$: the fermion contributes $-\tfrac43$ and the scalar $-\tfrac13$, and the two **add** rather than cancel. The result is transverse, and its transversality is the Ward identity and not a cancellation between the two diagrams.

**Why this is the model's first loop and its most quoted.** Because it fixes three things at once: the sign of the running (6.2), the photon's wavefunction counterterm (6.1), and the absence of a photon mass counterterm (the protected zero). Every later section cites the coefficient, and the article is where it is computed.

**The sign puzzle, stated up front.** A reader expects the fermion and scalar loops to have opposite signs, because a fermion loop carries $-1$ and a scalar loop $+1$. They do, but the Dirac trace carries $-4$ against the scalar's $+1$, and the two signs multiply: $(-1)(-4)=+4$ and $(+1)(+1)=+1$. So the two contributions have the **same sign** and their magnitudes are in the ratio $4:1$.

**What the article computes.** The two diagrams, the coefficients, the transversality, the divergence, and the sign product. It does not compute the two-loop corrections and it does not renormalise; 6.1 and 6.2 do those.

**Standing.** The rules of 4.2, dimensional regularisation, and the $\overline{\mathrm{MS}}$ scheme where a scheme is mentioned.

## The Two Diagrams

**The topology.** A photon of momentum $k$ splits into a matter–antimatter pair, which recombines. The two diagrams differ only in the matter line: one is a fermion loop, the other a scalar loop.

**The fermion loop's value.** With the vertex $-iq\gamma^{\mu}$ at each end and the fermion propagators between,

$$
i\Pi^{\mu\nu}_{\text{fermion}}(k)=(-1)(-iq)^{2}\int\frac{\mathrm{d}^{4}p}{(2\pi)^{4}}\frac{\mathrm{tr}\bigl[\gamma^{\mu}i(\slashed p+m_{1/2}c)\gamma^{\nu}i(\slashed p+\slashed k+m_{1/2}c)\bigr]}{(p^{2}-m_{1/2}^{2}c^{2})((p+k)^{2}-m_{1/2}^{2}c^{2})} .
$$

**The scalar loop's value.** With the vertex $-iq(p+p')^{\mu}$ and the seagull,

$$
i\Pi^{\mu\nu}_{\text{scalar}}(k)=(+1)(-iq)^{2}\int\frac{\mathrm{d}^{4}p}{(2\pi)^{4}}\frac{(2p+k)^{\mu}(2p+k)^{\nu}}{(p^{2}-m_0^{2})((p+k)^{2}-m_0^{2})}+i\Pi^{\mu\nu}_{\text{seagull}} .
$$

**Why the seagull appears only in the scalar's.** The fermion's vertex has no momentum factor, so its loop's longitudinal part is automatically transverse. The scalar's vertex does, and the seagull's contact term is what restores transversality. 5.4 separates the two contributions and shows the cancellation explicitly.

## The Coefficients

**The result.**

$$
\Pi^{\mu\nu}(k)=\frac{q^{2}}{2\pi^{2}}\bigl(k^{\mu}k^{\nu}-k^{2}g^{\mu\nu}\bigr)\Bigl[-\frac{4}{3}-\frac{1}{3}\Bigr]\ln\frac{\Lambda^{2}}{m^{2}}+\cdots
$$

so the bracket is $-\tfrac53$ before the logarithm, and the two carriers add. With one fermion and one scalar the coefficient is $-\tfrac53$ in these units, where a fermion alone would give $-\tfrac43$.

**Why the bracket is transverse.** The tensor $k^{\mu}k^{\nu}-k^{2}g^{\mu\nu}$ is the transverse projector in momentum space, up to a factor. Every term of $\Pi^{\mu\nu}$ is proportional to it, so $k_\mu\Pi^{\mu\nu}=0$ identically.

**Why the logarithm and not a power.** The integral is logarithmically divergent in four dimensions: the integrand falls as $p^{-4}$ at large $p$, and $\mathrm{d}^{4}p$ contributes $p^{4}$, so the product is $p^{0}$ and the integral is a log. The coefficient is the residue of the log, and it is a pure number times $q^{2}$.

**Why the two masses appear only inside the log.** The coefficient is mass-independent, which is the statement that the divergence is a short-distance effect and does not know the masses. The masses enter the finite part and the threshold behaviour (5.4), not the coefficient.

## Transversality

**The statement.** $k_\mu\Pi^{\mu\nu}(k)=0$.

**Why it holds.** Because the current is conserved. The Ward identity of 4.1 says $k_\mu\mathcal{M}^{\mu}=0$ at each vertex; applied to the self-energy, it says the longitudinal part of the vacuum polarisation vanishes. The identity is a consequence of the $U(1)$ symmetry and not of the diagrams' details.

**Why it is not a cancellation.** The two diagrams do not cancel each other's longitudinal parts; each diagram's longitudinal part vanishes once the Ward identity is used. A reader who computes the two separately and adds will find that each is transverse, and that the sum's transversality is therefore automatic. The statement is stronger than a cancellation and it is the reason the result is trustworthy.

**What it forbids.** A photon mass term. A mass term would be a $\Pi^{\mu\nu}(0)\propto g^{\mu\nu}$ piece, and transversality forbids it: the only tensor available is $k^{\mu}k^{\nu}-k^{2}g^{\mu\nu}$, which vanishes at $k=0$. So the photon stays massless, and 6.1's protected zero is this statement in the counterterm language.

**What would break it.** The massive branch of 8.1: the Proca field's current is not conserved, the Ward identity fails, and the longitudinal part survives. The failure is the branch's cost and the article's contrast.

## The Sign Product

**The two signs.**

| carrier | loop sign | trace factor | product |
|---|---|---|---|
| fermion | $-1$ | $-4$ (the Dirac trace's four components) | $+4$ |
| scalar | $+1$ | $+1$ | $+1$ |

**Why the product is what matters.** The diagram's contribution to $\Pi$ carries the product of the loop's sign and the trace's sign. The loop's sign is statistics; the trace's sign is spin. Their product is the same for both carriers, so the two contributions add.

**Why the scalar is exactly a quarter.** The ratio $4:1$ is the Dirac trace's four components against the scalar's one. The scalar loop is the fermion loop with the spin sum replaced by one, and the replacement is the whole of the difference.

**Where the ratio returns.** In 6.3's Euler–Heisenberg coefficients, where the scalar's are exactly a quarter of the fermion's, coefficient by coefficient. The ratio is the same ratio, appearing in a different calculation, and its reappearance is the consistency check that the two calculations share their spin structure.

**What the reader should not conclude.** That the scalar "screens a quarter as much" in a naive sense. The statement is about the coefficient of the transverse structure, and the coefficient is what the ratio names. The physical screening is the Fourier transform of the coefficient, and 6.4 computes it.

## The Divergence

**The form.** Logarithmic, transverse, and removed by the photon's wavefunction counterterm $\delta Z_A$.

**Why only $\delta Z_A$.** Because the divergence is proportional to the transverse projector, which is the same structure as the kinetic term. A mass counterterm would need a $g^{\mu\nu}$ piece, and there is none. So the counterterm list's first entry absorbs the whole divergence, and 6.1's count begins here.

**Why the divergence is the same for both carriers.** Because the coefficient is a sum of two pure numbers, and both are divergent in the same way. The scalar's logarithm has the same argument as the fermion's up to the mass, and the masses do not enter the coefficient. So the divergence is one divergence with coefficient $-\tfrac53$, not two.

**What the divergence is not.** It is not a quadratic divergence. A quadratic divergence would be a mass term, and transversality forbids it. The absence of the quadratic divergence is the statement that the photon's mass is protected, and it is the same statement as the protected zero.

## What the Coefficient Determines

**The running.** 6.2's beta function's coefficient is twice the residue of $\Pi$'s divergence, with the sign fixed by the definition. The $-\tfrac53$ is the input, and 6.2 derives $b=\tfrac53$ from it.

**The counterterm.** 6.1's $\delta Z_A$ is $-\tfrac53$ times the divergence. The sign is the one that makes the renormalised propagator's residue one.

**The screening.** 6.4's Uehling potential is the Fourier transform of the finite part, and its sign is the coefficient's sign. The potential's correction is attractive at short range because the coefficient is negative in the convention where the bare charge is larger than the renormalised one.

**The three uses are one number.** The coefficient is the article's output, and the three later articles are its three consumers. A reader who wants to know why the model's charge runs upward needs only this article's $-\tfrac53$ and 6.2's definition.

## The Integral, Written Out

**The fermion's trace.** $\mathrm{tr}[\gamma^{\mu}(\slashed p+m)\gamma^{\nu}(\slashed p+\slashed k+m)]$ evaluates to $4[2p^{\mu}p^{\nu}+p^{\mu}k^{\nu}+p^{\nu}k^{\mu}-g^{\mu\nu}(p^{2}+p\cdot k)-g^{\mu\nu}m^{2}]$, and the $4$ is the trace's dimension. The tensor's transverse projection is the article's structure.

**The Feynman parameters.** Combining the denominators gives an integral over $x$, and the shift $p\to p-xk$ makes the numerator symmetric. The symmetric numerator's $p^{\mu}p^{\nu}$ term is the divergence's, and the $x$-integral's value is the coefficient.

**The scalar's integral.** The same procedure with the vertex $(2p+k)^{\mu}$ gives the scalar's coefficient, and the seagull's tadpole is the $x$-independent term. The two combine into the transverse projection, and the coefficient is $-\tfrac13$.

**The dimensional regularisation.** In $d=4-2\epsilon$ the log becomes $1/\bar\epsilon+\ln(\mu^{2}/m^{2})$, and the coefficient is the residue. The scheme's $\overline{\mathrm{MS}}$ subtraction removes the $1/\bar\epsilon$, and the finite part is the log.

**The renormalised result.** $\Pi^{\mu\nu}_{\text{ren}}=(k^{\mu}k^{\nu}-k^{2}g^{\mu\nu})\frac{q^{2}}{2\pi^{2}}(-\tfrac53)\ln(\mu^{2}/m^{2})$, and its $\mu$-dependence is the running. The result's transversality is exact, and its coefficient is the article's output.

**The threshold's imaginary part.** Above $k^{2}=4m^{2}$ the log's argument is negative, and the log's imaginary part is the pair production. The optical theorem identifies it with the cross section, and the identification is the article's physical check.

## The Ward Identity's Two Uses

**The first use.** Transversality: $k_\mu\Pi^{\mu\nu}=0$. The identity is applied to the two-point function and it removes the longitudinal part, which is what makes the divergence a $\delta Z_A$ and not a mass.

**The second use.** The coupling's renormalisation: $Z_q=Z_A^{-1/2}$. The identity is applied to the three-point function and it relates the vertex's counterterm to the fermion's, which is 6.1's identity row.

**The unity.** Both uses are the current's conservation applied at different numbers of external legs. The two-point use is the divergence's transversality; the three-point use is the vertex's renormalisation. One symmetry, two arithmetic consequences.

**The check.** The two uses must be consistent: the coefficient that the first use computes must be the coefficient that the second use's beta function consumes. 6.2's $\tfrac53$ is the check, and its agreement is the article's cross-reference.

**The failure's signature.** In the massive branch the first use fails, and the failure is visible as a longitudinal divergence. The second use would fail too, and the branch's non-renormalisability (6.5) is the pair of failures.

**The reader's takeaway.** The Ward identity is not a technicality; it is the article's coefficient's existence condition. Without it the coefficient would not be transverse, and the running would not be the transverse structure's.

## The Optical Theorem's Check

**The statement.** The imaginary part of the self-energy at $k^{2}=s$ is $s$ times the total cross section for $e^{+}e^{-}\to$ anything at that energy. The theorem converts a loop's imaginary part into a rate.

**The model's case.** The only intermediate state is a fermion pair, so the imaginary part is the pair-production cross section. The scalar loop adds a scalar pair above its threshold.

**The computation.** The imaginary part is the residue of the log at $k^{2}=4m^{2}$, and the residue's value reproduces the Born cross section. The check is exact at one loop.

**The threshold behaviour.** Below threshold the imaginary part is zero and the real part is smooth. At threshold the imaginary part turns on as $\beta^{3}$ for the fermion (a $p$-wave) and as $\beta$ for the scalar ($s$-wave).

**The spin's signature.** The different threshold powers are the spin's: a fermion pair must be in a $p$-wave, a scalar pair can be in an $s$-wave. The powers are measurable and they distinguish the carriers.

**The lesson.** The self-energy's real part is the running; its imaginary part is the production rate. One loop, two observables, and the optical theorem ties them.

## Summary

Two diagrams, one coefficient, one sign. The fermion contributes $-\tfrac43$ and the scalar $-\tfrac13$, and they add because the loop sign and the trace sign multiply to the same sign for both. The result is transverse by the Ward identity and not by a cancellation, the divergence is transverse and absorbed by $\delta Z_A$, and the coefficient $-\tfrac53$ is the input to the running, the counterterm and the screening.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Pi^{\mu\nu}$ | the photon self-energy |
| $k^{\mu}$ | the photon momentum |
| $\Lambda$ | the regulator scale |
| $\delta Z_A$ | the photon wavefunction counterterm |
| $\slashed p$ | the Dirac slash |
| trace factor | the Dirac trace's $-4$ or the scalar's $+1$ |

## Further Reading

- *The Scalar Loop: What a Second Matter Carrier Adds to the Photon*, the scalar's contribution in isolation.
- *The Running of the Charge and the Two Thresholds*, the coefficient's first consumer.
- *The Counterterm Inventory: Seven, One Identity, and One Protected Zero*, its second.
- *The Uehling Potential and the Lamb Shift*, its third.
