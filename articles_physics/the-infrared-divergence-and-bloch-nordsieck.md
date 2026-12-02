# __The Infrared Divergence and Bloch–Nordsieck__

----> <a href="../articles_physics_simplified/the-infrared-divergence-and-bloch-nordsieck_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The infrared divergence cancels between the virtual correction and real emission, and the cancellation is the statement that **cross sections, not amplitudes, are the observables**. Neither the virtual correction nor the emission rate is finite on its own; their sum is, and the sum is what a detector measures.

**Why the infrared is a different divergence from the ultraviolet.** The ultraviolet divergence (5.1) is a short-distance effect and is removed by a counterterm. The infrared divergence is a long-distance effect and is *not* removed by a counterterm: it cancels between two physically distinct contributions, and the cancellation is exact.

**Why the cancellation is not a trick.** Because no detector resolves an arbitrarily soft photon. The cross section for "the process plus any number of photons below the detector's resolution" is finite, and that is the quantity experiment measures. The two terms are two halves of one integral over the unresolved radiation, and their sum is the integral.

**What the article does not do.** It does not compute the full NLO cross section — the corpus's QED articles have the calculation — and it does not discuss the collinear divergence of massless fermions, which the model's masses regulate. It states the two terms, the cancellation, and the interpretation.

**Standing.** The rules of 4.2, dimensional regularisation with an infrared regulator $\epsilon_{\mathrm{IR}}$, and the model's massive matter.

## The Two Contributions

**The virtual correction.** The one-loop vertex correction to the fermion–photon vertex, with a soft photon in the loop. Its value contains

$$
\mathcal{M}_{\text{virt}}\supset-\frac{q^{2}}{4\pi^{2}}\,\frac{1}{\epsilon_{\mathrm{IR}}}\ln\frac{-q^{2}}{m^{2}}\times\mathcal{M}_{\text{tree}} ,
$$

with $\epsilon_{\mathrm{IR}}$ the infrared regulator and $-q^{2}$ the momentum transfer.

**The real emission.** The bremsstrahlung rate, with one soft photon emitted. Its value contains

$$
\mathrm{d}\sigma_{\text{real}}\supset+\frac{q^{2}}{4\pi^{2}}\,\frac{1}{\epsilon_{\mathrm{IR}}}\ln\frac{-q^{2}}{m^{2}}\times\mathrm{d}\sigma_{\text{tree}} ,
$$

with the *opposite* sign.

**Why the signs are opposite.** Because the virtual correction is an interference term with a negative sign from the loop, and the real emission is a positive rate. The two are different physical processes, and their signs are fixed by their definitions.

**Why the logarithms are the same.** Because the soft photon's integral is the same in both: in the virtual case it is a loop integral with a soft momentum, and in the real case it is a phase-space integral with a soft momentum. The two integrals differ in the measure and agree in the soft limit.

## The Cancellation

**The statement.** $\mathcal{M}_{\text{virt}}+\mathcal{M}_{\text{real}}$ is finite as $\epsilon_{\mathrm{IR}}\to0$.

**The mechanism.** The soft photon's emission factor is universal: it factors out of the amplitude as $\sum_i q_i p_i\cdot\epsilon/(p_i\cdot k)$, the **eikonal factor**. The virtual correction is the same factor integrated over the loop, and the real emission is the same factor integrated over the phase space. The two integrals are the two halves of the same integral, and their sum is the full integral, which is finite.

**Why the eikonal factor is universal.** Because a soft photon cannot resolve the details of the hard process: it sees only the external particles' charges and momenta. That is the soft theorem, and it is the reason the cancellation is exact and not approximate.

**Why the cancellation is exponentiated.** For multiple soft photons the eikonal factors exponentiate, and the all-orders sum is the exponentiation of the one-loop result. The exponentiation is what makes the cancellation survive beyond one loop, and it is the statement that the infrared structure is universal.

**What the cancellation does not require.** It does not require the model to be abelian. The same cancellation holds in QCD, where the eikonal factor is the colour charge's. The abelian structure simplifies the computation and not the mechanism.

## Bloch–Nordsieck

**The theorem.** The infrared divergences cancel in the cross section for any process, provided that the cross section is inclusive over the emission of soft photons below a resolution energy $E_{\mathrm{res}}$.

**The statement's content.** The resolution energy is the detector's, not the theory's. A cross section with $E_{\mathrm{res}}=0$ is not defined; a cross section with $E_{\mathrm{res}}>0$ is finite, and its value depends logarithmically on $E_{\mathrm{res}}$.

**Why the theorem is a theorem and not a prescription.** Because the inclusive cross section is what a detector measures. A detector that cannot see photons below $E_{\mathrm{res}}$ measures the sum over all emissions below $E_{\mathrm{res}}$, and that sum is finite. The theorem is the statement that the sum is finite, and the prescription is the statement that the sum is the observable.

**What the theorem does not say.** It does not say that the amplitude is finite. The amplitude is not; the cross section is. The distinction is the article's first sentence, and it is the reason the article exists.

## The Resolution Dependence

**The form.** The finite cross section depends on $E_{\mathrm{res}}$ as

$$
\sigma(E_{\mathrm{res}})=\sigma_{0}\Bigl[1-\frac{q^{2}}{2\pi^{2}}\ln\frac{E_{\mathrm{res}}}{E}\ln\frac{-q^{2}}{m^{2}}+\cdots\Bigr],
$$

with $E$ the hard scale.

**Why the dependence is logarithmic and double.** One log from the soft integration's upper limit and one from the momentum transfer. The double log is the Sudakov logarithm's one-loop face.

**Why the dependence is not a problem.** Because it is a dependence on the *detector*, not on the theory. A different detector gives a different $E_{\mathrm{res}}$ and a different cross section, and the two are related by the same formula. The theory predicts the relation, and the relation is testable.

**What the dependence means for the model's predictions.** Any prediction of a cross section must specify the resolution, and the specification is part of the prediction. That is not a weakness; it is the correct statement of what a cross section is.

## What This Says About the Tree Amplitudes

**The tree amplitudes are the leading terms.** 4.3's Compton and 4.4's Møller amplitudes are the $\mathcal{O}(q^{2})$ terms, and the infrared structure is the $\mathcal{O}(q^{4})$ correction to them. The tree results are correct and incomplete: they are the first term of a series whose later terms are the loops and the emissions.

**Why the tree results are nevertheless useful.** Because the corrections are of order $q^{2}\ln$, and for $q^{2}/4\pi\approx1/137$ the logarithm must be large for the correction to matter. At ordinary energies the tree results are accurate, and the infrared structure is a precision correction.

**What the tree results do not contain.** They do not contain the resolution dependence, because they have no soft photons. The resolution dependence is a loop-and-emission effect, and it is the article's subject.

## The Model's Special Features

**The scalar's contribution.** The scalar also emits soft photons, and its eikonal factor is the same as the fermion's with the spin sum replaced by one. So the cancellation holds for the scalar's processes too, and the model's two carriers both satisfy Bloch–Nordsieck.

**Why the scalar does not change the cancellation's structure.** Because the eikonal factor depends on the charge and the momentum and not on the spin. The cancellation is spin-independent, and the model's two spins are two instances of one mechanism.

**What the quartic does.** Nothing to the infrared structure. The quartic is a non-derivative coupling, so it does not produce a soft-photon factor stronger than the eikonal one. The cancellation is unaffected, and the quartic's own infrared structure is trivial.

**Why the model's masses matter.** They regulate the collinear divergences that a massless theory would have. The model's matter is massive, so its only infrared divergences are the soft ones, and the soft ones cancel by Bloch–Nordsieck. A massless version would need a further cancellation for the collinear ones, and the model does not have that problem.

## The Eikonal Factor, Written Out

**The soft emission amplitude.** $\mathcal{M}_{\text{soft}}=e\sum_i q_i\frac{p_i\cdot\epsilon}{p_i\cdot k}\mathcal{M}_{\text{hard}}$, with the sum over the external charged legs. The factor is the eikonal, and it is universal because it depends only on the legs' charges and momenta.

**The virtual case.** The same factor appears in the vertex correction's soft limit, integrated over the loop momentum. The integral's infrared divergence is the eikonal's, and its coefficient is the same as the real case's.

**The cancellation.** The real emission's phase-space integral and the virtual correction's loop integral have opposite signs because the real emission is a rate and the virtual is an interference. Their sum is finite, and the sum's finiteness is the theorem.

**The exponentiation.** For $n$ soft photons the amplitude is the $n$-th power of the eikonal over $n!$, and the sum exponentiates. The exponentiation is the statement that the cancellation holds at every order, and it is the reason the theorem is not a one-loop accident.

**The resolution's role.** The detector's resolution $E_{\mathrm{res}}$ cuts the real emission's integral, and the cut's logarithm is the cross section's resolution dependence. The dependence is the Sudakov log's one-loop face, and it is the statement that the observable is the inclusive cross section.

**The check.** Combining the two terms at order $q^{2}$ gives a finite result, and the result's $E_{\mathrm{res}}$-dependence matches the measured QED radiative corrections. The check is the standard one, and the article's contribution is the statement that the model's second carrier does not change it.

## The Reader's Objections

**"Why is the amplitude not the observable?"** Because a detector cannot resolve an arbitrarily soft photon. The amplitude for a definite final state with no soft photons is unmeasurable in principle, and the inclusive cross section is what a detector measures.

**"Does the scalar's emission change the cancellation?"** No. Its eikonal factor is the same with the spin sum replaced by one, and the cancellation is spin-independent. The scalar's processes satisfy the theorem by the same mechanism.

**"Why does the model not have collinear divergences?"** Because its matter is massive, and a mass regulates the collinear region. A massless model would need a further cancellation, and the model's masses make the problem one-dimensional.

**"Is the resolution dependence a prediction?"** Yes: the coefficient of the log is predicted, and the $E_{\mathrm{res}}$ dependence is testable. The prediction is the same as QED's, and the model's addition is the scalar's contribution to the hard process.

**"What about the quartic's infrared structure?"** It is trivial: a non-derivative coupling produces no soft enhancement beyond the eikonal. The quartic does not affect the cancellation.

## The Sudakov Form Factor

**The quantity.** The vertex form factor with one hard photon and any number of soft ones, summed. It is the object whose logarithms exponentiate.

**The one-loop log.** $F_1\supset-\frac{\alpha}{2\pi}\ln^{2}(Q^{2}/m^{2})$ in the massless limit, the double logarithm of the Sudakov form factor. The model's massive matter replaces the second log by $\ln(Q/m)$, and the structure survives.

**The exponentiation.** The leading logs sum to $\exp[-\frac{\alpha}{2\pi}\ln^{2}]$, and the exponent is the eikonal's integral. The resummation is the statement that the logs are not a series' accident but an exponential's expansion.

**The physical reading.** A hard process with no soft radiation is exponentially unlikely: the form factor suppresses it. The suppression is the statement that the inclusive cross section is the observable, applied to the form factor.

**The model's version.** The scalar's emission contributes the same eikonal with the spin sum replaced by one, so the exponent's coefficient is the sum over charged legs of the charges' squares. The structure is QED's.

**Why it belongs here.** Because it is the finite part of the cancellation: the divergences cancel, and what remains is the logarithm that the exponentiation resums. The article's section is the cancellation's residue.

## Summary

The virtual correction and the real emission have opposite infrared divergences, and their sum is finite. The cancellation is the eikonal factor's universality, and it is the statement that cross sections, not amplitudes, are the observables. Bloch–Nordsieck makes the statement a theorem, the resolution energy makes it testable, and the model's two carriers both satisfy it because the eikonal factor is spin-independent.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\epsilon_{\mathrm{IR}}$ | the infrared regulator |
| $E_{\mathrm{res}}$ | the detector's resolution energy |
| $q^{2}$ | the momentum transfer |
| eikonal factor | $\sum_i q_i p_i\cdot\epsilon/(p_i\cdot k)$ |
| $\sigma(E_{\mathrm{res}})$ | the inclusive cross section |

## Further Reading

- *One Charge, Two Matter Carriers: The Vertex and Why It Is Universal*, the vertex whose correction is the virtual term.
- *Thomson and Compton Scattering: The Biquaternion Polarization Algebra*, the tree amplitude the correction modifies.
- *Vacuum Polarisation for One Abelian Charge*, the ultraviolet divergence, for contrast.
- *The Axial Anomaly with One Species*, the other place a classical statement fails.
