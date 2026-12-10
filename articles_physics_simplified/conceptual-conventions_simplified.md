# __Conceptual Conventions (simplified)__

----> <a href="../articles_physics/conceptual-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A concept is used in this corpus only when two conditions hold together — it must be consistent with mathematics, and no result of experiment may contradict it — and a concept that passes is then used either as preferred, when the algebra already contains it, or as unpreferred, when it is a working tool that brings something the algebra does not contain and is admitted only where the article declares the missing piece. One word is the exception: *gauge* is preferred in the single sense fixed below, the choice of how the same physics is written.

## The Load-Bearing Ideas

### 1. Both conditions bite

These articles make physical claims, so neither condition can be met by silence: a concept that is mathematically inconsistent produces a wrong equation, and a concept a measurement contradicts produces a wrong prediction. There is no third shelter in which the question becomes purely mathematical.

The two conditions are not a demand for derivation. Most equations here are transcribed from the literature, and a transcribed equation is a correct one; the conditions ask only whether a concept is a sound object and a safe one. Where a claim comes from is a separate ledger — the corpus derives the flat kinematics and imports the dynamics — and that ledger classifies claims, not concepts. The field is an element whether the equation it appears in is derived or transcribed.

### 2. Preferred versus unpreferred, not true versus false

| | Preferred | Unpreferred |
|---|---|---|
| What it is | the algebra, its display and its two sectors, written down, and one word admitted in a single sense | a working tool that brings a chosen frame, a basis other than the multiplication table, a root, or a piece of the algebra printed as though it were the whole |
| What it needs | nothing from outside: no root, idempotent, ideal, gamma matrix or metric supplied from outside | the missing piece declared once, at the head of the display |
| Status | written with no comment at all, except the one word whose single sense is fixed once | not false; written with the defect named |

The prose of the corpus argues one claim from the start, in short active sentences carrying one idea each, every claim with a warrant — a proof, a check, or a stated reading of the conventions.

### 3. The preferred concepts

- Biquaternions. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with units $e_t=1\otimes1$, $\vec e_x$, $\vec e_y$, $\vec e_z$, and an element $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_{\imath}=q_{\imath}+iq'_{\imath}$ (the scalar imaginary $i$ and real parts $q_{\imath}$, $q'_{\imath}$), that is eight real coordinates. One product fixes the rest, $e_{\imath}e_{\jmath}=\sum_\rho\varepsilon_{\imath\jmath\rho}e_\rho$ with $\varepsilon_{\imath\jmath\rho}\in\{0,+1,-1\}$ (the structure constants). No complex number appears in the table, because $i$ is central and carried by the coefficients; no matrix, column, ideal or projector appears in the definition.
- The two sectors. The anti-Hermitian subspace $\mathbb{B}_\Phi$ (the material sector) carries the four-vectors and the interval; the Hermitian subspace $\mathbb{B}_\Psi$ (the informational sector) carries the observables, the states and the spin generators. The algebra supplies the subspaces and their forms; identifying a subspace with a physical role is the programme's step, stated at every use.
- The unit metric of $\mathbb{B}$. The quaternionic norm is $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^2+Q_x^2+Q_y^2+Q_z^2$ (${}^{\natural}$ keeping the scalar and negating the three vectors), all four coefficients $+1$, so the metric is the unit metric $\delta_{\mu\nu}=(1,1,1,1)$: on real coefficients the ordinary Euclidean metric, positive definite, no direction singled out by a sign. The metric is the same on both sectors: with $Q_t=iq'_t$ the time square is negative because $i^{2}=-1$, and the interval is $-r_t^{\prime\,2}+r_x^2+r_y^2+r_z^2$. Nothing is absorbed — the $i$ stays in the coefficient and there is one metric.
- The $4\times4$ AXF matrices. An element is four complex coordinates and left multiplication by it is an operator on that space; the AXF matrices represent that operator in the four-unit basis, $L_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=[\tilde Qe_{\jmath}]_{\imath}$. Their entries are the multiplication table, so the display adds no datum — no axis and no metric — and no other basis keeps them this sparse.
- The word *gauge*. A gauge is the choice of how the same physics is written — the rule that picks one of the equivalent descriptions, in practice the gauge-fixing condition with its parameter $\xi$. This is the only meaning the word keeps; in particular, the other meanings are not kept. It does not name the group, the connection, the transformation or the invariance; those keep their plain names — the group, the connection $A_\mu$, the local frame rotation, local frame independence. The frame it chooses is the local frame, and the choice itself is the choice of frame. A quantity is gauge-independent when changing the writing does not change it: $b_0$ is, $Z_3$ is not, and $Z_g=Z_1Z_3^{-3/2}$ is. The rotor reading fits this algebra: a rotor for the transformation, a rotor-valued connection for the field. The word is not avoided; it is used wherever the choice is meant.

### 4. The unpreferred concepts and their defects

- The Pauli matrices $\sigma_\eta$: the array carries a preferred axis, and neither the algebra nor the sentence names it; isotropy is measured, so the axis is a defect and not a notation.
- The five basis operators, $\mathbf{g}_\mu$: they carry a preferred frame, and with it a preferred axis, unnamed; the frame is a defect.
- A Clifford algebra as a foundation: it starts from a quadratic form, so a metric is imposed on the algebra before the algebra is read. The biquaternion algebra carries its own form, $\tilde Q\tilde Q^{\natural}=\sum_\mu Q_\mu^2$, and the sector fixes the signs; a metric supplied from outside is a preferred datum. (The identification with $\mathrm{Cl}_{3,0}$ is exact, and it brings an inertia and a second simple factor that the algebra does not have.)
- The Wick rotation, $r'_t\mapsto-i\tau$: the series uses one name for two operations. The contour rotation $r'_t\mapsto-i\tau$ continues the material coordinate off the real axis, and at real $\tau$ its source is not a point of $\mathbb{B}_\Phi$ — it is not a map between the subspaces. The relabelling of one coefficient, $ir'_t\mapsto\tau$, is the map $W=\mathrm{diag}(-i,1,1,1)$; it carries a point of $\mathbb{B}_\Phi$ to a point of $\mathbb{B}_H$, the inertia from $(3,1)$ to $(4,0)$, and the light cone away. That second operation is a change of the reality condition on one continued field, $\flat\to\bar{\cdot}$ with $\flat=\bar{\cdot}\circ W^{2}$, and not an identification of two objects: $\mathbb{B}_H$ is closed under multiplication and $\mathbb{B}_\Phi$ is not, so no ring map carries one onto the other.

### 5. The line letters and the word *colour*

The letters $r,g,b$ and the phrase "four colours" read as though a property existed and as though four of them made a group. Neither is true here. Above $M_{\mathrm{VR}}$ (the scale at which the group structure changes) the group is one simple factor, $\mathrm{SU}(4)$, acting on a quartet of lines; a letter names one of those lines, and a cell label $i\bar j$ names the two lines a direction connects. No $\mathrm{SU}(3)$ is made local above $M_{\mathrm{VR}}$, so there is no strong group for a letter to be a charge of. Below $M_{\mathrm{VR}}$ an $\mathrm{SU}(3)$ factor exists and the eight directions of the $3\times3$ block are its connections, but even there the letters are coordinates on its adjoint, not charges: they rotate under a local transformation, so no invariant operator reads one off.

The defects are precise. The phrase "four colours" is the one to avoid, because it reads as a group with four members when the object is four lines of one multiplet. Write *four lines* for $(t,x,y,z)$ and *twelve directions and three diagonal directions* for the fifteen. The letters are admitted only with *The Three Lines in $\mathrm{SU}(4)$* beside them, and that article states the test: a sentence that reads a letter as a property is physics only if it survives a relabelling of the four lines.

And the word standard physics uses for such a property — *colour* — is retired here: nothing of the kind is ever observed in nature. Confinement, imported as standard physics, keeps every non-singlet state out of the asymptotic spectrum: no isolated quark and no isolated gluon is observed, and every particle that is observed is a singlet. What the measurements fix is the count, three; none of them returns the property. That is the second condition biting. The letter is not a property a detector can report; it is a coordinate on a table. So the letter is admitted as notation and rejected as a physical property.

The word *gluon* above $M_{\mathrm{VR}}$ has the same shape of defect: it names a particle of a phase and is written as though that particle existed at every scale. Above $M_{\mathrm{VR}}$ there is one coupling to one simple group and no octet of particles; what exists there is a set of eight directions — the ones that annihilate the declared lepton line — and a set is not a particle content. The word is kept for the phase below $M_{\mathrm{VR}}$, where the eight are the connections of an unbroken $\mathrm{SU}(3)$ factor, and above $M_{\mathrm{VR}}$ it is written only with its phase named. The same rule governs *leptoquark* and *the $B-L$ boson*: each is a cell name held on deposit until the breaking makes the cell a particle.

## Five-Sentence Summary

1. A concept enters the corpus only if it is consistent with mathematics and no measurement contradicts it, and both conditions bite because the articles make physical claims.
2. The conditions do not demand derivation: they ask whether a concept is a sound and a safe object, while the derived-kinematics/imported-dynamics ledger classifies claims instead.
3. Four concepts are preferred because the algebra contains them whole: the biquaternion algebra with eight real coordinates and structure constants in $\{0,+1,-1\}$, the two sectors, the unit metric $\delta_{\mu\nu}=(1,1,1,1)$ on which $i^{2}=-1$ alone makes the time square negative, and the $4\times4$ AXF display that adds no datum. One word is preferred in one sense: *gauge*, the choice of how the same physics is written, and the other meanings are not kept.
4. The unpreferred concepts — Pauli matrices, gamma matrices, Clifford as foundation, the Wick rotation — are working tools, each admitted only with its defect declared once.
5. The line letters are coordinates, not properties: above $M_{\mathrm{VR}}$ there is one $\mathrm{SU}(4)$ on four lines with no local $\mathrm{SU}(3)$, confinement leaves only singlets so no detector returns the property, and the measurements fix the count three.

## One-Sentence Version

Use a concept only when mathematics and experiment both allow it, prefer what the algebra already contains, and admit a working tool only when the article names the frame, sign, dimension or ambiguity it brings.

## What This Simplification Omits

- The Further Reading and the article's own summary of itself; the full prose of the two spatial entries and the remaining rhetorical framing of the introduction.

Kept: both conditions and the no-third-shelter argument; the derivation-versus-transcription distinction; the preferred/unpreferred split with the not-false qualification; the four preferred concepts with the eight real coordinates, the structure constants, $\delta_{\mu\nu}$, $i^{2}=-1$, the interval $-r_t^{\prime\,2}+r_x^2+r_y^2+r_z^2$ and the AXF formula; the Pauli, gamma and Clifford defects; the two Wick operations with $W=\mathrm{diag}(-i,1,1,1)$ and $(3,1)\to(4,0)$; the preferred *gauge* in its one sense and the plain names for the objects it used to cover; and the line-letter test with $M_{\mathrm{VR}}$, $\mathrm{SU}(4)$, the count three, the confinement half and the retirement of *colour*.
