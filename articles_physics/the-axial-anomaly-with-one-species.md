# __The Axial Anomaly with One Species__

----> <a href="../articles_physics_simplified/the-axial-anomaly-with-one-species_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** With one fermion species the axial anomaly's coefficient is $q^{2}/16\pi^{2}$, **nothing cancels it**, and no regulator removes it. The Standard Model cancels its anomalies by summing over species; the model has one species, so the sum is a single term, and a single term is not zero.

**Why this is the model's most consequential loop.** The vacuum polarisation (5.1) changes a number; the anomaly changes a *symmetry*. It is the one place where a classical symmetry of the functional is destroyed by the quantum theory, and the destruction is not a regulator artefact but a theorem.

**Why "with one species" is in the title.** Because the anomaly's cancellation is a *counting* statement: the sum of the species' charges' cubes (for the non-abelian case) or the sum of the fermion loops (for the abelian one) must vanish. One species cannot sum to zero. The title's phrase is the whole of the difference from the Standard Model's cancellation.

**What the article does not do.** It does not derive the anomaly's coefficient from the path integral in full — the Fujikawa derivation is cited and summarised — and it does not discuss the $\theta$ angle's physics beyond stating its absence. It states the coefficient, the non-cancellation, and the two derivations' agreement.

**Standing.** The Dirac field of §3, the triangle diagram of 4.2, and the model's one species.

## The Axial Current

**The definition.** $j^{\mu}_{5}=\bar\psi\gamma^{\mu}\gamma^{5}\psi$, the current associated with the axial phase rotation $\psi\mapsto e^{i\alpha\gamma^{5}}\psi$.

**The classical conservation.** At the level of the functional, the axial rotation is a symmetry of the massless Dirac term, and the Noether procedure gives $\partial_\mu j^{\mu}_{5}=2im_{1/2}\bar\psi\gamma^{5}\psi$. For a massless fermion the right side vanishes, and the current is conserved.

**What the mass term does.** It breaks the axial symmetry explicitly. So even classically the current is not conserved for a massive fermion, and the anomaly is only meaningful in the massless limit, where the classical conservation would hold.

**Why the model's fermion is massive.** Because $m_{1/2}\neq0$ in 1.1. So the axial current is classically non-conserved, and the anomaly is a *further* non-conservation that survives as $m_{1/2}\to0$. The article's statement is about the massless limit, and the massive case is the limit plus the mass term.

## The Triangle

**The diagram.** A fermion loop with one axial vertex and two vector vertices: the AVV triangle. It is the lowest-order diagram that can violate the axial Ward identity, because it has one axial and two vector legs and the axial identity is the one at stake.

**The two identities.** The vector Ward identities $k_\mu\mathcal{M}^{\mu\nu\rho}=0$ hold, because the vector current is conserved (4.1). The axial identity $\partial_\mu j^{\mu}_{5}=0$ fails, and the failure is the anomaly.

**What the triangle shows.** The two vector identities and the axial identity cannot all hold simultaneously. The triangle's three Ward identities are linearly dependent, and satisfying the two vector ones forces the axial one to fail by a fixed amount. The amount is the anomaly's coefficient.

**Why the failure is forced.** Because the triangle's amplitude is a sum of three terms, and the three terms' longitudinal parts are related by the trace's cyclicity. Imposing two of the three identities fixes the third's violation. There is no freedom left, and that is why the anomaly is a theorem rather than a choice.

## The Coefficient

**The result.**

$$
\partial_\mu j^{\mu}_{5}=\frac{q^{2}}{16\pi^{2}}\,\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}+2im_{1/2}\bar\psi\gamma^{5}\psi .
$$

**Why $q^{2}$ and not $q^{4}$.** The triangle has two vector vertices, each with one $q$, so the coefficient is $q^{2}$ times a pure number. The pure number is $1/16\pi^{2}$, which is $(4\pi)^{-2}$: the loop's standard factor.

**Why the epsilon structure.** The axial current is a pseudovector, so its divergence is a pseudoscalar, and the only pseudoscalar built from $F$ is $\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}$. The structure is fixed by parity, and the coefficient is the only freedom.

**Why the coefficient is regulator-independent.** The anomaly is the one-loop triangle's exact result, and its value is fixed by the requirement that the two vector Ward identities hold. A different regulator would have to violate one of them to change the coefficient, and the vector identities are the ones the model needs. So the coefficient is the same in every scheme, and that is the anomaly's defining property.

## The Two Derivations

**The diagrammatic one.** Compute the triangle, impose the two vector Ward identities, and read off the axial violation. The computation is the one summarised above, and its result is the coefficient.

**The path-integral one.** Fujikawa's: the axial rotation is a change of integration variable in the fermionic path integral, and the measure is not invariant. The Jacobian is

$$
\mathcal{J}=\exp\Bigl(-2i\alpha\int\mathrm{d}^{4}r\,\frac{q^{2}}{16\pi^{2}}\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}\Bigr),
$$

and the Jacobian's exponent is the anomaly.

**Why the two agree.** Because both compute the same thing — the variation of the effective action under the axial rotation — and both must give the same answer, since the effective action is unique. The agreement is the strongest evidence that the anomaly is not an artefact of one method.

**What the agreement rules out.** A regulator that removes the anomaly. Such a regulator would have to make the Jacobian trivial, which would require the measure to be invariant, which it is not. So no regulator removes the anomaly, and that is the article's negative claim.

## No Cancellation

**The Standard Model's cancellation.** There the anomaly's coefficient is a sum over the species' charges:

$$
\sum_{\text{species}}q_{i}^{2}=0\quad\text{(for the abelian factor)},\qquad
\sum_{\text{species}}\text{(cubic Casimirs)}=0\quad\text{(for the non-abelian)}.
$$

The sums vanish because the species' charges are chosen to make them vanish. The cancellation is a *constraint* on the matter content, and the Standard Model's content satisfies it.

**The model's sum.** One species, so the sum is $q^{2}$, and $q^{2}\neq0$. There is no second species whose charge could cancel the first's.

**Why the model does not add a species to cancel.** Because its one-species move (1.1) is the category's specification. Adding a second species to cancel the anomaly would change the model, and the change would be a different category. So the model *has* the anomaly, and the article's job is to state it rather than to remove it.

**What the anomaly does to the model.** It makes the axial $U(1)$ anomalous: the classical symmetry is not a symmetry of the quantum theory. The consequences are the $\pi^{0}\to\gamma\gamma$ rate in the display (where the anomaly is the decay's mechanism) and, in this model, the statement that the axial charge is not conserved even for a massless fermion.

## The $\theta$ Angle, and Its Absence

**What it would be.** A term $\theta\,q^{2}\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}/16\pi^{2}$ in the functional, with $\theta$ a parameter.

**Why the model does not have it.** Because 1.1's functional is the five terms, and the $\theta$ term is a total derivative that the corpus's construction does not include. Its absence is one of 1.1's absences, and the anomaly is what makes its absence *physical*: the term would be a genuine parameter if it were present, and its absence is a choice.

**Why the anomaly and the $\theta$ term are the same object.** The anomaly's coefficient is the $\theta$ term's coefficient with $\theta$ replaced by the axial rotation's angle. So the anomaly is the statement that the axial rotation shifts $\theta$, and the $\theta$ term is the statement that the shift is observable. The two are one structure seen from two sides, and the article's last section is the statement of that unity.

**What the corpus's $\theta$-angle articles do.** They treat the term as a parameter of the display and compute its consequences. This model has no such parameter, and the anomaly's presence is the reason the absence is worth stating.

## The Triangle, Written Out

**The amplitude.** $\mathcal{M}^{\mu\nu\rho}$ with the axial vertex $\gamma^{\rho}\gamma^{5}$ and two vector vertices. The loop integral is logarithmically divergent and its superficial degree is one, so the divergence's coefficient is the anomaly's.

**The three Ward identities.** $k_\mu\mathcal{M}^{\mu\nu\rho}$, $k'_\nu\mathcal{M}^{\mu\nu\rho}$ and $(k+k')_\rho\mathcal{M}^{\mu\nu\rho}$ are the vector, vector and axial identities. The three are linearly dependent, and any two can be imposed.

**The imposition.** Imposing the two vector identities fixes the axial one's violation to be $2q^{2}/(4\pi^{2})$ times the epsilon structure. The factor is the anomaly's, and the factor of two is the two vector vertices' symmetry.

**The regularisation's role.** A gauge-invariant regulator preserves the vector identities and therefore produces the axial violation. A regulator that preserved the axial identity would break the vector ones, and the choice is the choice of which symmetry to keep. The model keeps the vector ones, because they are the $U(1)$'s.

**The Fujikawa check.** The measure's Jacobian gives the same coefficient, and the agreement is the statement that the anomaly is not a diagram's artefact. The two derivations use different objects — the triangle and the measure — and their agreement is the strongest evidence.

**The massive case.** The mass term adds $2im\bar\psi\gamma^{5}\psi$ to the divergence, and the anomaly is the mass-independent part. The article's statement is the massless limit's, and the massive case is the limit plus the mass term.

## The Reader's Objections

**"Only one species — is that a problem?"** It is the model's specification (1.1). The Standard Model's anomaly cancellation is a constraint on its matter content; the model's content does not satisfy it, and the non-cancellation is the model's honest statement rather than a defect to be patched.

**"Can a regulator remove it?"** No. The anomaly is the measure's, and no regulator changes the measure's transformation. A regulator that removed the anomaly would have to make the Jacobian trivial, and the Jacobian is not.

**"Is the anomaly observable in this model?"** The axial current is not a gauge current, so the anomaly does not threaten the model's consistency. It is a statement about a global symmetry's failure, and its consequences are the axial charge's non-conservation.

**"Why does the display need the cancellation?"** Because the display gauges the axial symmetry in part, and a gauged anomaly would be a consistency failure. The model does not gauge the axial symmetry, so the anomaly is a fact and not a crisis.

**"What is the $\theta$ term's status?"** Absent from the functional (1.1), and its absence is a choice. The anomaly is the statement that the axial rotation would shift $\theta$ if $\theta$ existed, and the absence makes the shift unobservable.

## The Anomaly's Measure Face

**The path integral.** $Z=\int\mathcal{D}\bar\psi\mathcal{D}\psi\,e^{iS}$. A chiral rotation of the integration variables is a change of variables, and its Jacobian is not one.

**The Jacobian.** $\mathcal{J}=\exp[-i\int\mathrm{d}^{4}x\,\alpha(x)\,q^{2}F\tilde F/(16\pi^{2})]$. The exponent's coefficient is the anomaly, and it is independent of the regularisation because the Jacobian is a property of the measure.

**The eigenbasis.** The Dirac operator's eigenfunctions diagonalise the rotation's generator, and the Jacobian's trace is the sum of the eigenvalues' signs. The sum's regularisation gives the same coefficient as the triangle.

**Why the two agree.** The triangle is the one-loop diagram; the Jacobian is the measure's response. Both compute the same triangle's coefficient, one in perturbation theory and one exactly, and their agreement is the theorem's strongest form.

**The shift's meaning.** The rotation moves the functional by a total derivative, so the action is invariant but the measure is not. The anomaly is the statement that the measure sees what the action does not.

**The analogy.** In the display the same Jacobian makes the $\eta'$ massive and the $\pi^{0}$ decay. The model has neither, because it has neither the extra species nor the broken symmetry.

## Summary

One species gives an axial anomaly with coefficient $q^{2}/16\pi^{2}$, and nothing cancels it. The triangle and the Fujikawa Jacobian agree, and the agreement rules out a regulator that removes it. The Standard Model cancels by summing over species; the model has one species, so the sum is one term. The $\theta$ term's absence is a choice, and the anomaly is what makes the choice physical.

## Summary of Notation

| symbol | meaning |
|---|---|
| $j^{\mu}_{5}$ | the axial current $\bar\psi\gamma^{\mu}\gamma^{5}\psi$ |
| $\gamma^{5}$ | $i\gamma^{0}\gamma^{1}\gamma^{2}\gamma^{3}$ |
| $\epsilon^{\mu\nu\rho\sigma}$ | the Levi-Civita symbol |
| $\mathcal{J}$ | the Fujikawa Jacobian |
| $\theta$ | the vacuum angle, absent from the functional |

## Further Reading

- *One Charge, Two Matter Carriers: The Vertex and Why It Is Universal*, the vector Ward identity the anomaly's derivation uses.
- *The Model: One Lagrangian, Three Carriers, and One Charge*, the one-species move.
- *The Eighteen Parameters of the Standard Model*, where $\theta$ is a parameter of the display.
- *The Infrared Divergence and Bloch–Nordsieck*, the other place a classical statement fails quantum-mechanically.
