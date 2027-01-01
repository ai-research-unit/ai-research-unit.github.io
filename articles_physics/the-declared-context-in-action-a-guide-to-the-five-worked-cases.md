# __The Declared Context in Action: A Guide to the Five Worked Cases__

## Introduction

This guide introduces the five worked cases of the declared context. Each case takes one object of the subcategory *Biquaternion Universe Reduced Quantum Physics* — the declared context $\mathbb{A}_{\vec u}$ and the structures built from one chosen axis — and works it out on one small system with exact numbers. The aim is double: to see the object in arithmetic, and to see what is and is not claimed for it.

**The object.** For a unit vector $\vec u\in\mathbb{R}^{3}$ the declared context is the maximal commutative subalgebra

$$
\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u),\qquad \vec u^{2}=-e_t,\qquad (i\vec u)^{2}=+e_t .
$$

It is declared, not derived: nothing in $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ singles out a line of $\mathbb{R}^{3}$, and the choice is the reader's, for one reading. Inside $\mathbb{A}_{\vec u}$ the reader finds the Boolean alternative; outside it, the rest of the state.

## The Chain, and Where the Corpus States Each Link

| link | datum | object | the article |
| --- | --- | --- | --- |
| 1 | one unit vector $\vec u$ | the Hermitian root $i\vec u$, $i\vec u$ of square $+e_t$ | [The Chosen Axis: One Direction, One Involution, One Bit](the-chosen-axis-one-direction-one-involution-one-bit.html) |
| 2 | 1 | the two projectors $\tilde\Pi_{\pm}=\tfrac12(e_t\pm i\vec u)$ | idem, and [The Declared Context Is the Reduced Biquaternion Algebra](the-declared-context-is-the-reduced-biquaternion-algebra.html) |
| 3 | 2 | the four Peirce corners $\tilde\Pi_{\varsigma}A\tilde\Pi_{\varsigma'}$ | [The Peirce Coordinates of a State](the-peirce-coordinates-of-a-state-the-record-on-the-diagonal-and-the-coherence-off-it.html) |
| 4 | 3 and an ordered transverse pair | the two nilpotents $\vec\Pi_{\mathrm{nil},\pm\mp}$ (one orientation bit) | [The Chosen Axis…](the-chosen-axis-one-direction-one-involution-one-bit.html), [The Glue of the Two Carriers](the-glue-of-the-two-carriers-the-morita-context-of-a-chosen-axis.html) |
| 5 | 3 | the diagonal corners: the copy $\mathbb{A}_{\vec u}\cong\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$ | [The Calculus of a Declared Context](the-calculus-of-a-declared-context-what-the-reduced-layer-supplies.html) |
| 6 | 2 and a state | the record $(p_+,p_-)$ on a segment; the channel $\Xi_{\vec u}$ | [The Peirce Coordinates of a State…](the-peirce-coordinates-of-a-state-the-record-on-the-diagonal-and-the-coherence-off-it.html) |

**The price.** Every link is paid by the one above and by no later datum: the axis buys the involution and the projectors; the projectors buy the four corners; the diagonal corners are the context; the transverse pair buys the nilpotents and costs one orientation bit. The chain is strict, and the worked cases respect it: each of them stops at the link it names.

## The Numbers

Every case uses one of two exact choices: the axis $\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z$ (the 3–4–5 triple: $\vec u\cdot\vec e_x=0.6$, $\vec u\cdot\vec e_z=0.8$, the transverse radius of a unit state is $0.8$), and the coordinate axes $\vec e_x,\vec e_y,\vec e_z$. With those, every square root, every weight and every purity is a rational number and can be checked by hand.

**The conventions.** $\vec e_x\vec e_y=\vec e_z$ (right-handed); $\vec e_{\imath}^{\,2}=-e_t$; $i$ the central scalar imaginary; the state is the Hermitian element $\tilde\varpi=\tfrac12(e_t+i\vec s)$ with $\vec s\in\mathbb{R}^{3}$, $2\,\mathrm{Sc}\,\tilde\varpi=1$, $\lvert\vec s\rvert\le1$ (pure at $\lvert\vec s\rvert=1$); the Born weight is $p=2\,\mathrm{Sc}(\tilde\Pi\tilde\varpi)$; $N(\tilde Q)=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$; ${}^{*}$ conjugates the coefficients and negates the vectors.

## The Five Cases

| case | system | what is computed | the point |
| --- | --- | --- | --- |
| [Worked Case: One Qubit, One Chosen Axis](worked-case-one-qubit-one-chosen-axis-the-bit-the-dephasing-and-the-transverse-part.html) | one qubit, one axis | projectors, the two weights, the dephasing, the purity, three axes, a commutator | the record is the diagonal of a chosen basis; the transverse part is what the context does not hold |
| [Worked Case: Evolutions That Keep the Axis](worked-case-evolutions-that-keep-the-axis-the-normaliser-at-work.html) | one qubit, four unitaries | the rotation of the axis under conjugation | the axis is kept by the normaliser only: the diagonal torus and the exchange |
| [Worked Case: Two Qubits, Four Atoms](worked-case-two-qubits-four-atoms-the-product-context-of-two-declared-axes.html) | two qubits | the product context, four atoms, the weights of a Bell idempotent | the context is chosen per factor, and the dephasing deletes the transverse correlations |
| [Worked Case: One Axis, Two Sectors](worked-case-one-axis-two-sectors-the-projector-and-the-null-ray.html) | one axis, two sectors | $i\tilde\Pi_{\pm}$ in $\mathbb{B}_{\Psi}$ and in $\mathbb{B}_{\Phi}$ | the sector decides the reading; the switch $i\cdot$ is not a homomorphism |
| [Worked Case: The Dual-Number Centraliser](worked-case-the-dual-number-centraliser-a-declaration-that-buys-no-bit.html) | one element, non-Hermitian | the centraliser of $e_t+\vec N$ with $\vec N^{2}=0$ | a declaration that buys no bit |

**The negative control.** Case 05 is the one to read with the others: a commutative two-dimensional context with no non-trivial idempotent. The corpus's declared context is not the centraliser of any non-Hermitian element; it is the centraliser of the Hermitian root $i\vec u$, and the Hermitian condition is what makes the centraliser two-point.

## What These Cases Do Not Do

- They claim no dynamics, no time scale and no decoherence time. The dephasing channel is the conditional expectation of the finite algebra, not an evolution.
- They claim no einselection: no statement that a physical apparatus picks $\vec u$. The axis is chosen by the reader, for one reading, and by nothing in the algebra.
- They do not use the phrase *classical domain*: the object is the declared context, and the pair $(p_+,p_-)$ is the record. Where the dictionary of Copenhagen is meant, the article is named.
- They fit no experiment and quote no measured number.

## Summary

The declared context of a unit vector $\vec u$ is the maximal commutative subalgebra $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ of the biquaternion algebra $\mathbb{B}$. The five worked cases check the chain from the axis to the record — the involution $i\vec u$, the projectors $\tilde\Pi_{\pm}$, the four Peirce corners, the nilpotents at the price of one orientation bit, the diagonal copy $\mathbb{C}\oplus\mathbb{C}$, the conditional expectation — and each computes one link on an exact small system: the weights, dephasing and commutator of one qubit; the normaliser of the axis; the product context of two qubits; the axis in the two sectors; and the dual-number centraliser that carries no bit. Each case stops at the link it names, claims no dynamics, no einselection and no classical domain, and uses the axis $\vec u=\tfrac35\vec e_x+\tfrac45\vec e_z$ or the coordinate axes so that every number is rational.

**The negative control.** Case 05 is a commutative two-dimensional centraliser with no non-trivial idempotent: a declaration of that kind names a plane in the algebra and buys no bit. The Hermitian root is what makes a centraliser two-pointed.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\vec u$ | unit vector in $\mathbb{R}^{3}$; $\vec u^{2}=-e_t$ |
| $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ | the declared context; maximal commutative subalgebra of $\mathbb{B}$ |
| $i\vec u$ | Hermitian root of $+e_t$; $(i\vec u)^{2}=+e_t$ |
| $\tilde\Pi_{\pm}=\tfrac12(e_t\pm i\vec u)$ | the two projectors of the axis |
| $\tilde\Pi_{\varsigma}A\tilde\Pi_{\varsigma'}$ | the four Peirce corners |
| $\vec\Pi_{\mathrm{nil},\pm\mp}$ | the two nilpotent corners; one orientation bit |
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$ | the diagonal copy of the declared context |
| $\tilde\varpi=\tfrac12(e_t+i\vec s)$ | state; $2\,\mathrm{Sc}(\tilde\varpi)=1$, $|\vec s|\le1$ |
| $p_{\pm}=2\,\mathrm{Sc}(\tilde\Pi_{\pm}\tilde\varpi)$ | Born weights; the record |
| $\Xi_{\vec u}$ | conditional expectation onto $\mathbb{A}_{\vec u}$; the dephasing channel |
| $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$ | quaternionic norm |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | informational and material sectors |

## Further Reading

- [The Classical Domain as a Declared Context: A Dictionary for Copenhagen's Formal Skeleton](the-classical-domain-as-a-declared-context-a-dictionary-for-copenhagens-formal-skeleton.html)
- [The Declared Context Is the Reduced Biquaternion Algebra](the-declared-context-is-the-reduced-biquaternion-algebra.html)
- [The Calculus of a Declared Context: What the Reduced Layer Supplies](the-calculus-of-a-declared-context-what-the-reduced-layer-supplies.html)
- [The Normaliser of a Declared Context: Which Evolutions Keep the Axis](the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html)
- [The Boolean Algebra of $n$ Declared Axes: The Record of $n$ Qubits](the-boolean-algebra-of-n-declared-axes-the-classical-record-of-n-qubits.html)
- [The Dual-Number Context: A Declaration That Carries No Bit](the-dual-number-context-a-declaration-that-carries-no-bit.html)
- [One Axis, Two Sectors: The Measurement Axis and the Null Ray](one-axis-two-sectors-the-measurement-axis-and-the-null-ray.html)
- [Worked Case: The Record Criterion — Fixed by the Channel and No Lower Rung](worked-case-the-record-criterion-fixed-by-the-channel-and-no-lower-rung.html), a sixth case outside this chain: the same axis and the same channel, read against the one fermionic mode, where the number operator turns out to be a pointer idempotent.
