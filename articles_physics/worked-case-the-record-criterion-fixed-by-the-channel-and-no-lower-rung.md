# __Worked Case: The Record Criterion — Fixed by the Channel and No Lower Rung__

----> <a href="../articles_physics_simplified/worked-case-the-record-criterion-fixed-by-the-channel-and-no-lower-rung_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The additional theory of [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html) defines a record as a localized excitation that the declared channel leaves fixed and that has no lower rung to fall to. Does the finite one-fermionic-mode core contain an excitation that satisfies both halves? The article that proposes the criterion says no worked case is on record. This is the computation, and its answer is more interesting than a yes or a no: **it contains exactly one candidate, and the second half of the definition has to be read as the flavour article's clause — no lower level with the same quantum numbers — or the criterion is unsatisfiable in any ladder.**

**The numbers.** The declared axis and the mode axis are one axis, the corpus's 3–4–5 direction,

$$
\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z,\qquad \vec u^{\,2}=-e_t .
$$

Its perpendicular triad is $\vec u_1=\tfrac45\vec e_x-\tfrac35\vec e_z$, $\vec u_2=\vec e_y$, with $\vec u_1\vec u_2=\vec u$; every entry of this case is rational in the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$.

**What is asked.** Five questions.

1. The two pointer idempotents of $\vec u$, and the fixed points of the dephasing channel.
2. The fermionic mode at the same axis: the raising and lowering pair, the number operator, the rungs of the tower.
3. Is the number operator a pointer idempotent?
4. The criterion, evaluated: the fixed half; the "no lower rung" half under its two readings; the candidate set.
5. The same rung under a pointer axis that is not the mode axis.

**The answers.** $\Pi_\pm=\tfrac12(e_t\pm i\vec u)$ are the fixed points; the mode's lowering and raising elements $\vec\Pi_{\mathrm{nil},\pm\mp}=\tfrac12(i\vec u_1\mp\vec u_2)$ satisfy $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ with squares zero; and **the number operator is exactly the pointer idempotent**, $N=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tfrac12(e_t-i\vec u)=\Pi_-$, with $e_t-N=\Pi_+$. So the tower has two rungs and both are fixed points of the channel. Read energetically, the criterion selects nothing, in this core or in any two-rung tower: the bottom rung is the ground and not an excitation. Read sectorially — no lower level **with the same quantum numbers** — the second half selects both rungs and "an excitation" selects the occupied one: **the candidate set is the single rung $\Pi_-$, with $N=1$.** Under a pointer axis $\vec v=\vec e_x$ the channel moves that rung, $\Xi_{\vec v}(\Pi_-)-\Pi_-=\tfrac25 i\vec e_z\ne 0$, and the candidate set is empty.

**The conventions.** The algebra is that of *Algebra and Element Conventions*: $\vec e_x\vec e_y=\vec e_z$, $\vec e_\imath^{\,2}=-e_t$, $i$ central. The pointer idempotents, the channel and the Peirce basis at a declared direction are those of the *A Chosen Axis* series and of [Worked Case: One Qubit, One Chosen Axis](worked-case-one-qubit-one-chosen-axis-the-bit-the-dephasing-and-the-transverse-part.html); the one fermionic mode is that of [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html), used with its own axis conventions.

## 1. The Axis, the Triad and the Two Projectors

The declared direction, its perpendicular pair and the products that define the frame:

$$
\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z,\qquad
\vec u_1=\tfrac45\vec e_x-\tfrac35\vec e_z,\qquad
\vec u_2=\vec e_y,
$$
$$
\vec u_1\vec u_2=\vec u,\qquad \vec u_1\vec u_2+\vec u_2\vec u_1=0,\qquad \vec u^{2}=-e_t .
$$

The two pointer idempotents, in coefficients:

$$
\Pi_\pm=\tfrac12(e_t\pm i\vec u)=\tfrac12e_t\pm\tfrac3{10}i\vec e_x\pm\tfrac25i\vec e_z .
$$

They satisfy $\Pi_\pm^{2}=\Pi_\pm$, $\Pi_+\Pi_-=0$ and $\Pi_++\Pi_-=e_t$: exact, with no residual.

**The channel.** The dephasing channel at the declared axis is $\Xi_{\vec u}(\tilde\varpi)=\Pi_+\tilde\varpi\Pi_++\Pi_-\tilde\varpi\Pi_-$. Its fixed set is the pointer diameter: $\Xi_{\vec u}(\Pi_\pm)=\Pi_\pm$ exactly, and for the pure state $\tilde\varpi=\tfrac12(e_t+i\vec e_x)$ the image is $\tfrac12(e_t+\tfrac35 i\vec u)$, a point of the segment strictly between the endpoints, since $\vec u\cdot\vec e_x=\tfrac35$. The two endpoints are the only fixed **idempotents**: a fixed point $\tfrac12(e_t+s\,i\vec u)$ is idempotent iff $s=\pm1$.

That is the first half of the criterion in the corpus's own form: a record must be a fixed point of this channel, and the only fixed points that are idempotents — the only candidates for a localized state of a declared context — are $\Pi_+$ and $\Pi_-$.

## 2. The Fermionic Mode at the Same Axis

At the declared direction the corpus's raising and lowering pair is

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_1-\vec u_2)=\tfrac25 i\vec e_x-\tfrac12\vec e_y-\tfrac3{10}i\vec e_z,\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_1+\vec u_2)=\tfrac25 i\vec e_x+\tfrac12\vec e_y-\tfrac3{10}i\vec e_z .
$$

The two canonical facts, both exact:

$$
\big(\vec\Pi_{\mathrm{nil},\pm\mp}\big)^2=0,\qquad
\big\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\big\}=e_t ,
$$

and the ladder has two links and no more: $\vec\Pi_{\mathrm{nil},-+}\Pi_+=\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},+-}\Pi_-=\vec\Pi_{\mathrm{nil},+-}$, while $\vec\Pi_{\mathrm{nil},-+}\Pi_-=0$ and $\vec\Pi_{\mathrm{nil},+-}\Pi_+=0$. The tower is therefore **two rungs tall**, and the rungs are $\Pi_+$ and $\Pi_-$.

## 3. The Number Operator Is a Pointer Idempotent

The number operator is the product

$$
N=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}
=\tfrac14(i\vec u_1+\vec u_2)(i\vec u_1-\vec u_2)
=\tfrac12(e_t-i\vec u)=\Pi_- ,
$$

using $\vec u_1^{2}=\vec u_2^{2}=-e_t$ and $\vec u_1\vec u_2=\vec u$. The complementary idempotent is $e_t-N=\tfrac12(e_t+i\vec u)=\Pi_+$.

**This is the fact the case turns on.** In the one-mode core the number operator of the mode at a declared axis **is** one of the two pointer idempotents of that same axis, and the vacuum idempotent is the other. The rung that carries the particle and the pointer endpoint that reads "1" are the same element of $\mathbb B$; the rung that carries no particle and the endpoint that reads "0" are the same element too. It is a coincidence of the one-mode truncation — the tightest possible form of it, since one fermionic mode has a two-level number operator and the declared axis has a two-point fixed set — and it is not claimed to survive in a tower with more than two rungs, where the number operator has more than two eigenvalues and the pointer idempotents still only two.

## 4. The Fixed Half: Both Rungs

Because $N=\Pi_-$, the two rungs are the two fixed points of §*1*, each fixed exactly, $\Xi_{\vec u}(\Pi_\pm)=\Pi_\pm$.

The Born weights of the two rungs along the same axis are the endpoints: $2\,\mathrm{Sc}(\Pi_+\Pi_-)=0$ and $2\,\mathrm{Sc}(\Pi_-\Pi_-)=1$. So the fixed half of the criterion does not separate the rungs. It selects both.

## 5. The Second Half, Under Its Two Readings

**Reading (i): "no lower rung" energetically.** Declare a Hamiltonian; the only natural one is $H=\omega N$ with $\omega>0$, whose two rung energies $2\,\mathrm{Sc}(H\Pi_\pm)$ are $0$ and $\omega$. The bottom rung is the vacuum. An *excitation* is then a rung above the bottom, so the only excitation is $\Pi_-$, and it has a lower rung: the candidate set is empty. Declare instead $H=-\omega N$ — the reversed ordering, a posit and not a consequence of anything — and the energies are $0$ and $-\omega$: the occupied rung is now the bottom, the vacuum is the excitation, and the vacuum has a lower rung, so again the candidate set is empty.

The outcome does not depend on the declaration, and that is the general point: **in any ladder the bottom rung is its ground state and therefore is not an excitation, and every other rung has a lower rung. Read energetically, "an excitation with no lower rung" is unsatisfiable in any tower** — not specifically in this core. The reading makes the definition self-defeating, which is why the worked case forces a decision about it.

**Reading (ii): "no lower level with the same quantum numbers" — the flavour clause.** The corpus's ladder article states the second half as a decay criterion: a level decays only if a lower level exists **with the same quantum numbers** and enough phase space; rung 1 in that application is stable because nothing beneath it carries its charges ([The Excitation Ladder Theory of Flavour](the-excitation-ladder-theory-of-flavour.html)). Read this way the half needs no Hamiltonian; it needs the quantum numbers.

In the one-mode core there is exactly one quantum number, the number operator's own, and it grades the mode algebra: $[N,\vec\Pi_{\mathrm{nil},-+}]=\vec\Pi_{\mathrm{nil},-+}$ and $[N,\vec\Pi_{\mathrm{nil},+-}]=-\vec\Pi_{\mathrm{nil},+-}$, so a ladder step changes $N$ by one and the two rungs lie in the sectors $N=0$ and $N=1$. The level $N=1$ has no lower level in **its** sector: the sector $N=1$ is one-dimensional in the one-mode truncation, and the only lower rung is in the sector $N=0$. Reaching it requires a step that changes $N$ by one, which is a particle leaving the mode; the truncation has no mode for it to go to. So the second half, read sectorially, selects both rungs — each is the lowest of its own sector — and for a trivial reason: one rung per sector.

**The candidate set.** Crossing the three clauses — an *excitation* ($N=1$, not the vacuum), *fixed by the channel* (both are), *no lower level with the same quantum numbers* (both are) — leaves exactly one rung:

$$
\boxed{\;\text{candidate record: }\Pi_-=\tfrac12(e_t-i\vec u),\qquad N=1,\qquad \Xi_{\vec u}(\Pi_-)=\Pi_- \;.}
$$

**What the figure is not.** It is not a selection of an outcome: the criterion says what would count as a record once one is actual. It is not a proof that the identification holds, since the sectorial half is satisfied here for the degenerate reason of a one-rung sector. And the candidate is one-excitation, not macroscopic: the record space of a declared context is $\mathbb C^{2^n}$, finite, and the continuum record is not in this core.

## 6. A Pointer Axis That Is Not the Mode Axis

Take $\vec v=\vec e_x$. The channel's fixed points are then $Q_\pm=\tfrac12(e_t\pm i\vec e_x)$, and the occupied rung is moved:

$$
\Xi_{\vec v}(\Pi_-)=\tfrac12\big(e_t-(\vec v\cdot\vec u)i\vec v\big)=\tfrac12\big(e_t-\tfrac35 i\vec e_x\big),
\qquad
\Xi_{\vec v}(\Pi_-)-\Pi_-=\tfrac25 i\vec e_z\ne 0 .
$$

The difference is purely transverse: the channel keeps the projection and deletes $\tfrac25i\vec e_z$. The dephased rung is a point strictly inside the $\vec v$-segment, with weights $2\,\mathrm{Sc}(Q_+\Pi_-)=\tfrac15$ and $2\,\mathrm{Sc}(Q_-\Pi_-)=\tfrac45$.

So the fixed half fails outright, and the candidate set is empty for every pointer axis that is not $\pm\vec u$ (the two axes give the same pair of idempotents). **The record of §*5* is a record only relative to the axis that was declared; with the wrong axis there is no candidate in the core at all.** That is the sense in which the criterion is doubly conditional: on the axis, and on how the second half is read.

## 7. What the Worked Case Establishes and What It Does Not

**Established (exact computation).**

1. In the one-mode core with the pointer axis declared as the mode axis, the number operator is the pointer idempotent, $N=\Pi_-$, and the vacuum is the other.
2. The fixed half of the criterion selects both rungs; the sectorial reading of the second half also selects both; the word *excitation* selects one. The candidate set is $\{\Pi_-\}$.
3. The energetic reading of the second half selects nothing, in this core or in any tower, because the bottom rung is the ground. **The definition's "no lower rung" must therefore be read as the flavour clause, "no lower level with the same quantum numbers", or the criterion cannot be satisfied by anything.**
4. With a pointer axis different from the mode axis, the rung is moved by the channel — here by $\tfrac25i\vec e_z$ — and no candidate exists.

**Not established.**

- **That the identification is testable.** The two halves coincide here because $N=\Pi_-$: the one-mode coincidence makes the case degenerate, so it cannot display a channel that agrees or disagrees with a tower for an independent reason. The non-degenerate case — a tower with more than two rungs, or a pointer axis not tied to a mode — has no worked example on record.
- **That the candidate survives a continuum limit.** The candidate is one excitation in $\mathbb C^2$; a macroscopic record space needs the limit, field algebra or scale that the corpus states it does not supply.
- **Nothing about which outcome occurs.** The selection step is untouched: the criterion is about what would count as a record, not about what makes one actual.

**The falsifier that this case sharpens.** If the two halves are meant to converge, then a mechanism with a pointer channel and no stable tower, or a stable tower and no pointer channel, breaks the identification; the degenerate case above is what agreement looks like when the two coincide by construction. What would make the case informative is a tower whose rungs are not pointer idempotents of the declared axis — nothing in the corpus supplies one.

## Checks

All checks were run in exact rational arithmetic (no floating point), on the biquaternion multiplication $(q_0,\vec q)(r_0,\vec r)=(q_0r_0-\vec q\cdot\vec r,\ q_0\vec r+r_0\vec q+\vec q\times\vec r)$ with quaternion conjugation fixing the scalar and negating the vector part, at the axis $\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z$ and $\vec v=\vec e_x$.

**1. The frame and the projectors.** $\vec u^{2}+e_t=0$, $\vec u_1\vec u_2-\vec u=0$, $\vec u_1\vec u_2+\vec u_2\vec u_1=0$; $\Pi_\pm^{2}-\Pi_\pm=0$, $\Pi_+\Pi_-=0$, $\Pi_++\Pi_-=e_t$: deviations $0$.

**2. The mode.** $(\vec\Pi_{\mathrm{nil},\pm\mp})^2=0$ and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$: deviations $0$; the link identities $\vec\Pi_{\mathrm{nil},-+}\Pi_+=\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},+-}\Pi_-=\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\Pi_-=0$, $\vec\Pi_{\mathrm{nil},+-}\Pi_+=0$: deviations $0$.

**3. The coincidence.** $N=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tfrac12(e_t-i\vec u)=\Pi_-$ and $e_t-N=\Pi_+$: deviations $0$; $[N,\vec\Pi_{\mathrm{nil},-+}]-\vec\Pi_{\mathrm{nil},-+}=0$, $[N,\vec\Pi_{\mathrm{nil},+-}]+\vec\Pi_{\mathrm{nil},+-}=0$.

**4. The channel.** $\Xi_{\vec u}(\Pi_\pm)=\Pi_\pm$, $\Xi_{\vec u}\big(\tfrac12(e_t+i\vec e_x)\big)=\tfrac12(e_t+\tfrac35i\vec u)$, $\Xi_{\vec v}(\Pi_-)=\tfrac12(e_t-\tfrac35i\vec e_x)$, and $\Xi_{\vec v}(\Pi_-)-\Pi_-=\tfrac25i\vec e_z$: deviations $0$.

**5. The rung energies.** $2\,\mathrm{Sc}(H\Pi_+)=0$, $2\,\mathrm{Sc}(H\Pi_-)=\omega$ for $H=\omega N$; $0$ and $-\omega$ for $H=-\omega N$: exact, no residual.

**6. The weights.** $2\,\mathrm{Sc}(\Pi_+\Pi_-)=0$, $2\,\mathrm{Sc}(\Pi_-\Pi_-)=1$ along $\vec u$; $2\,\mathrm{Sc}(Q_+\Pi_-)=\tfrac15$, $2\,\mathrm{Sc}(Q_-\Pi_-)=\tfrac45$ along $\vec v=\vec e_x$: exact.

The record of the criterion is an excitation; the probability fluid of the fluid series is the polar reading of the excitations' field, (O6), one element per event.

**The probability fluid and the excitation content.** The probability fluid of the fluid corpus is the polar reading of one element of $\mathbb B$ at each event, a function of its eight real data alone, and it carries no equation of its own. This block labels that element the **excitation content**: its equation is the excitation layer, (O6), $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, with the polar word, the pair and $\digamma_{\mathrm{qnt}}$, recorded as the corpus's and imported ([The Equations of the Particle Ocean](the-equations-of-the-particle-ocean-an-ocean-with-a-tide-and-no-water.html), [The Drops and the Water](the-drops-and-the-water-the-excitation-layer-the-two-wave-speeds-and-the-selection-gap-in-equation-language.html)). So **the probability fluid describes the excitation content on the medium, and is not the medium**: the medium's only wave equation is the metric's, (O5), the water's own wave equation is the one the ocean lacks, and identity is refused on five counts — carrier, variables, frame, domain, order ([The Spacetime Medium and the Probability Fluid](the-spacetime-medium-and-the-probability-fluid-constitutive-response-constituent-substance-and-the-excitation-content.html)). The relation is a labelling and not a derivation: no source $T_{\imath\jmath}$ from the excitations' stress in (O5), no coefficient from the grain in (O6), the sectors coupling only through the Lorentz rotor conjugation — the two absences being the selection gap written as equations. It gives no Born weight, no frequency and no stochastic law ([Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), §*The Excitation Content and the Probability Fluid*).

## Summary

- The case asks whether the ocean-particle theory's record criterion is satisfied in the finite one-fermionic-mode core. It is satisfied by exactly one rung, and that rung is degenerate.
- The number operator of the mode at a declared axis is that axis's pointer idempotent: $N=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tfrac12(e_t-i\vec u)=\Pi_-$, and $e_t-N=\Pi_+$. The tower's two rungs are the channel's two fixed points.
- The fixed half of the criterion selects both rungs. The second half, read energetically ("no lower energy rung"), selects nothing in any tower, because the bottom rung is the ground state; read sectorially — the flavour article's "no lower level with the same quantum numbers" — it selects both rungs here, degenerately, since each number sector has one rung.
- Crossing the three clauses (excitation, fixed, no lower level in its sector) gives one candidate: the occupied rung $\Pi_-$, $N=1$.
- With a pointer axis different from the mode axis the rung is moved by the channel, by $\tfrac25i\vec e_z$ for $\vec v=\vec e_x$, and the candidate set is empty.
- What it settles: the criterion is satisfiable, and its second half must be the flavour clause, not an energy ordering. What it does not settle: any non-degenerate test of the identification, any continuum record, or which outcome occurs.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\vec u$ | the declared axis, $\tfrac35\vec e_x+\tfrac45\vec e_z$ |
| $\vec u_1,\vec u_2$ | the perpendicular pair, $\tfrac45\vec e_x-\tfrac35\vec e_z$ and $\vec e_y$, with $\vec u_1\vec u_2=\vec u$ |
| $\Pi_\pm$ | $\tfrac12(e_t\pm i\vec u)$, the two pointer idempotents and the two rungs |
| $\vec\Pi_{\mathrm{nil},\pm\mp}$ | the lowering and raising elements $\tfrac12(i\vec u_1\mp\vec u_2)$ |
| $N$ | the number operator $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\Pi_-$ |
| $\Xi_{\vec u}$ | the dephasing channel, $\rho\mapsto\Pi_+\rho\Pi_++\Pi_-\rho\Pi_-$ |
| $\vec v$, $Q_\pm$ | a second declared axis, $\vec e_x$, and its idempotents $\tfrac12(e_t\pm i\vec e_x)$ |
| $2\,\mathrm{Sc}$ | the Born pairing, the double scalar |

## Further Reading

- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the criterion this case evaluates and for the status of the identification.
- [Decoherence as Idempotent Projection](decoherence-as-idempotent-projection.html), for the channel, its fixed points and the segment.
- [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html), for the one fermionic mode and the absence of a bosonic ladder.
- [The Excitation Ladder Theory of Flavour](the-excitation-ladder-theory-of-flavour.html), for the "no lower level with the same quantum numbers" clause that the second half of the criterion has to borrow.
- [Worked Case: One Qubit, One Chosen Axis](worked-case-one-qubit-one-chosen-axis-the-bit-the-dephasing-and-the-transverse-part.html), for the same axis and channel with the weights and the transverse part.
- [The Boolean Algebra of n Declared Axes: The Classical Record of n Qubits](the-boolean-algebra-of-n-declared-axes-the-classical-record-of-n-qubits.html), for the finiteness of the record space.
- [What the Biquaternion Algebra Cannot Do: A Catalogue of Algebraic Obstructions](what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html), for O18 and O19, which bound what the criterion can be.
