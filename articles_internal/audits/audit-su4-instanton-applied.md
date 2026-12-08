# __What Was Applied: The $\mathrm{SU}(4)$ Instanton__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Companion to `audit-su4-instanton.md`.* **The decisions were taken and the patches made. Two articles changed: the instanton article and the Lagrangian article.**

## The Changes

| where | change |
|---|---|
| Introduction | "a free parameter of the model" → "a free coefficient of the Lagrangian — and a redundant one above $M_{\mathrm{VR}}$" |
| Introduction, scope | "why it does not arise here in the same form" → "why it does not arise above $M_{\mathrm{VR}}$" |
| §*The Topological Term* | $\theta$ term's coefficient $g^{2}/32\pi^{2}\operatorname{tr}\to g^{2}/16\pi^{2}\operatorname{tr}$ |
| §*The Topological Term* | the two integrality displays made genuinely equivalent: $\frac{g^{2}}{16\pi^{2}}\int\operatorname{tr}$ and $\frac{g^{2}}{32\pi^{2}}\int F_{a}\tilde F_{a}$, each evaluated on one BPST instanton to $1$ |
| §*The Topological Term* | the periodicity clause now shows $e^{2\pi i n}=1$ for every integer $n$ |
| §*The Topological Term* | "$\theta_4$ is a parameter of the phase and not a redundancy" → "weights every winding sector", with the observable question deferred |
| §*The Action and Its Size* | "the largest number in the block" → "the largest dimensionless number in the coupling block" |
| §*The Action and Its Size* | the accuracy claim given its warrant: every instanton quantity carries $e^{-S}$, forty-five orders below the one-loop accuracy |
| §*The Action and Its Size* | $S(M_{\mathrm{VR}})$: $108.6$ → $108.8$, from $\alpha_4(M_{\mathrm{VR}})=0.05776$; "half a unit" → "six tenths" |
| §*The Moduli* | orientation count's justification: $4Nk$, five removed, then $8$ (embedding orbit) $+3$ (own $\mathrm{SU}(2)$) $=11$ |
| §*The Moduli* | "three of the fifteen directions" given the representative-choice qualifier |
| §*The Moduli* | "the maximal embedding" → the block embedding $\mathbf2\oplus\mathbf1\oplus\mathbf1$, with the principal one named as what "maximal" would mean |
| §*The Moduli* | embedding-independence scoped to the action and the charge, not the moduli count or the spectrum |
| §$\theta_4$ | new subsection *The Anomaly Makes $\theta_4$ Removable, Not Physical*: connection anomaly $0$, axial coefficient positive, massless fermions let the rotation remove the angle, $\bar\theta_4=\theta_4+\arg\det m=0$ because $m=0$ |
| §$\theta_4$ | the axion bullet reframed from a price paid to a non-issue, and strong $CP$ stated as neither solved nor inherited |
| §*The Checks* | the $M_{\mathrm{VR}}$ row corrected; rows added for the $\theta$ period, the connection anomaly, the axial coefficient; the orientation row replaced by $15-7+3$ |
| §*Summary* | the $\theta_4$ sentence rewritten to the redundancy; "largest number" → "largest exponent" |
| Notation | $\theta_4$ row annotated; $\bar\theta_4$ row added |
| Further Reading | *The Sixteen Above $M_{\mathrm{VR}}$* (the $m=0$ the argument rests on) and *The Axion and the Peccei–Quinn Mechanism* (the parameter $\theta_4$ is not) |
| `the-lagrangian-and-the-primordial-model.md` | line 67: $\theta_4$ "free parameter of the theory" → "free parameter of the Lagrangian", with a pointer to the redundancy; the $CP$ sentence moved from $\theta_4$ to $\arg\det m$ and the Yukawa phases |
| `the-lagrangian-and-the-primordial-model.md` | the omission bullet and the notation row: "free" → "free in the Lagrangian", with the redundancy noted |

## The Decisions

- **D1. $\theta_4$'s status: taken, in the direction the review opposed.** The article now says the parameter is redundant above $M_{\mathrm{VR}}$. The warrant is the companion article's own $m=0$ and the positivity of the axial coefficient, and neither is a new assumption.
- **D2. The normalisation: corrected.** It is the change that makes the article's own $2\pi$ period true.
- **D3. The justification: replaced**, with a derivation that checks at $N=2,3,4$.
- **D4. The minor items: all six applied.**

## What the Correction Did Not Touch

**No number in the article moved except $S(M_{\mathrm{VR}})$.** The action, the suppression, the moduli, the cutoff and the transcription argument never used $\theta_4$. **The $M_{\mathrm{VR}}$ value moved because the coupling article's $b_0$ changed, not because of anything in this pass.**

## The Two Claims That Changed Status

- *"$\theta_4$ is physical because the content is anomaly-free"* → **false**. The content is anomaly-free in the representative sense and anomalous in the axial sense, and the second is the one that would have made the angle physical — had the fermions been massive.
- *"the standard one is the maximal embedding"* → **false**. The standard is the block embedding, and it is the least maximal of the four.

**Both were in sentences that asserted rather than argued**, which is the pattern worth watching: the article's derivations are sound and its asides are where it slipped.
