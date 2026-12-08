# __What Quantisation Adds and What It Does Not: Structure Against Number__

----> <a href="what-quantisation-adds-and-what-it-does-not-structure-against-number_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Quantisation is the largest single step in the category. What does it add to the model, and what does it leave untouched? The answer is a ledger with two columns, and the ledger is this article. Its purpose is to prevent two errors that the corpus's own literature contains: the overclaim that quantisation "completes" the theory, and the underclaim that it "changes nothing".

**The answer.** Quantisation adds a **state space**, **operators**, a **vacuum**, **particles** and an **$S$-matrix**. It adds **no parameter**, **no field**, **no symmetry** and **no Standard Model**. Four numbers before the promotion, four after; three carriers before, three after; one $U(1)$ before, one after.

**Why the ledger is needed.** Because the promotion is a large algebraic step and its consequences are easy to overstate in one direction and understate in the other. A reader who says "quantisation explains the particles" has confused "produces the particle *concept*" with "explains the particle *spectrum*". A reader who says "quantisation is just notation" has confused "the functional is the same" with "the theory is the same".

**What the ledger is not.** It is not a survey of quantum field theory. It is a list of what *this* promotion, applied to *this* functional, adds. Every row is checked against §1's inventory, and the check is the article's method.

**Standing.** The promotion of 2.3 and the functional of 1.1, with no further input.

## The Ledger

**The additions.**

| object | before the promotion | after the promotion |
|---|---|---|
| the field | a function on spacetime | an operator-valued distribution |
| the state | a configuration | a vector in a Hilbert space |
| the vacuum | a configuration with $\phi=0$ | the state annihilated by all $a$ |
| the particle | a mode of the field | a state $a^{\dagger}\|0\rangle$ |
| the observable | a functional | a (self-adjoint) operator |
| the amplitude | a solution | a matrix element $\langle f\|S\|i\rangle$ |
| the spectrum | a set of frequencies | a set of energy eigenvalues |

**The non-additions.**

| object | before | after |
|---|---|---|
| the parameters | $m_{1/2},m_0,q,\varpi_{\mathrm{cpl}}$ | the same four |
| the fields | photon, fermion, scalar | the same three |
| the symmetry | $U(1)$ | the same $U(1)$ |
| the dimensions | four | four |
| the absences | the nine of 1.1 | the same nine |

**What the two tables say together.** The promotion is a change of *category* — from functions to operators, from configurations to states — and not a change of *content*. The content is fixed by the functional, and the functional is untouched.

## What the Algebra Supplies

**Three things, and no more.**

*The module.* The promotion needs a space for the operators to act on. The algebra $\mathbb{B}_\Psi$ supplies it: the Hermitian sector is a module over the algebra, and the operators of 2.3 are operators on that module.

*The vacuum.* The vacuum is a particular element of the module — the minimal idempotent's image, which the corpus's *The Biquaternion Vacuum as a Minimal Idempotent* constructs. The promotion does not supply a vacuum; the algebra does.

*The imaginary unit.* The $1/i\frac{1}{2\pi}$ needs an $i$ that commutes with everything, and the algebra's centre supplies it. Without the centre's complex structure, the factor would not be definable inside the algebra, and the promotion would have to be imported whole.

**What the algebra withholds.** Everything else. The ladder, the vertices, the propagators and the loops are *applied to* the module and are not contained in it. 9.2's per-carrier ledger is the detailed version of that sentence.

## The Obstruction: No Bosonic Ladder

**The claim.** There is no oscillator pair inside $\mathbb{B}_\Psi$ satisfying $[\tilde Q_1,\tilde Q_2]=i\frac{1}{2\pi}\,e_t$.

**The proof.** Both $\tilde Q_1$ and $\tilde Q_2$ are Hermitian elements of the algebra. Their commutator is therefore anti-Hermitian: $[\tilde Q_1,\tilde Q_2]^{\dagger}=-[\tilde Q_1,\tilde Q_2]$. But $i\frac{1}{2\pi} e_t$ is *anti*-Hermitian too — $(i\frac{1}{2\pi} e_t)^{\dagger}=-i\frac{1}{2\pi} e_t$ — so the Hermiticity does not immediately forbid the equation. What forbids it is the *centre*: the right side is central (it is a multiple of $e_t$), so the left side must be central, so $[\tilde Q_1,\tilde Q_2]$ commutes with every element. But a commutator of two elements of a simple algebra's Hermitian sector is central only if it vanishes, and $i\frac{1}{2\pi} e_t\neq0$. Contradiction.

**What is done instead.** The ladder is built *over* the module: $\tilde Q_1,\tilde Q_2$ become operators on a Fock space constructed from the module, not elements of the algebra. This is exactly what standard quantisation does, and the algebra's contribution is to supply the module the Fock space is built on.

**Why the obstruction is the article's sharpest result.** Because it is a *negative* result that is proved rather than asserted. The corpus could have claimed a native bosonic ladder; the obstruction shows it cannot, and 9.2's ledger then says what is native and what is not. A category that stated the obstruction honestly is stronger than one that overclaimed.

## The One Native Fermionic Mode

**The finding.** Inside $\mathbb{B}_\Psi$ there is exactly one mode whose creation operator is an element of the algebra, and it is fermionic. The nilpotence of the fermionic ladder — $a^{2}=0$ — is a property of the algebra's own structure, and it is the one place where the algebra does more than supply a module.

**Why one and not a field.** A field needs infinitely many modes, one per momentum. The algebra supplies one at a fixed momentum; the rest are the Fock space's. So the native content is one mode, and the corpus's *Fock Space and Creation/Annihilation Operators* says so explicitly: "one fermionic mode inside the algebra and what its creator creates."

**What the one mode is good for.** It is the existence proof that the algebra's structure is compatible with a fermionic ladder. It is not a model of the electron, and 9.2 is careful to say so.

## The $U(1)$ Ceiling

**The claim.** The promotion cannot enlarge the symmetry group, and the group's dimension is bounded by the centre's.

**The argument.** The promotion's $\frac{1}{2\pi}$-dependent factor is central, and every symmetry the promoted theory has must commute with it. The symmetries that commute with the centre are exactly the phase rotations of the centre — the $U(1)$ — and no larger group. So the promoted theory's internal symmetry is $U(1)$, and it is $U(1)$ because the algebra's centre is one-dimensional.

**Why the ceiling matters.** It is the structural reason the category cannot reach the Standard Model's $\mathrm{SU}(2)\times\mathrm{SU}(3)$. The absence is not a choice of scope; it is a theorem about the algebra's centre, and 9.1's parent article states it as the reason the display's group is not reachable.

**What the ceiling does not forbid.** It does not forbid *importing* a larger group and quantising it in the biquaternion notation. It forbids *deriving* one from the algebra. The distinction is the difference between "the algebra supplies $U(1)$" and "the algebra can describe $\mathrm{SU}(3)$", and 9.2's ledger records both.

## What Quantisation Does Not Do

**It does not fix a parameter.** The four numbers are the same four. A reader who expects the promotion to determine $q$ will be disappointed, and 1.2 is where the disappointment is explained: $q$ is a parameter in every branch.

**It does not choose the branch.** The massless versus massive vector is a choice made in 1.1, and the promotion inherits it. The promoted massive theory has the third polarisation and the non-renormalisability of 8.1; the promotion neither creates nor removes them.

**It does not remove the absences.** The nine absences of 1.1 are still nine. Quantisation does not produce a second species, a Yukawa coupling, or colour.

**It does not make the theory finite.** The loops of §5 diverge, the counterterms of 6.1 are needed, and the limits of 6.5 remain. Quantisation is what makes the loops *exist* — a classical theory has no loops — and it is not what makes them finite.

**The four sentences in one.** Quantisation changes what the fields are, not what they are of; it produces the particle concept, not the particle spectrum; it inherits the branch; it creates the loops and not their finiteness.

## Why the Ledger Is the Category's Honesty

**The overclaim.** "The framework derives quantum field theory." The ledger refutes it: the bosonic ladder is imported, the loops are imported, and the group is bounded by the centre. What the framework derives is the *carrier structure*, and that is a real result and not the one the overclaim states.

**The underclaim.** "The framework is just notation for the standard theory." The ledger refutes it too: the module, the vacuum, the centre's imaginary unit and the one native fermionic mode are not notation. They are structural facts that the standard theory does not have, and 9.2's table records them row by row.

**The correct sentence.** The framework provides a carrier structure in which the standard quantisation has a natural home, adds one native fermionic mode and no bosonic one, and bounds the internal group by $U(1)$.

**Why the sentence is worth the article.** Because it is checkable. Every clause corresponds to a row of the two tables, and a reader who doubts a clause can check the row. That is what an honest ledger buys.

## The Ledger's Method

**The comparison's unit.** Each row compares a pre-promotion object with its post-promotion counterpart, and the comparison's unit is the object itself. A row is "added" if the post-promotion object has no pre-promotion counterpart, and "unchanged" if the two are the same.

**The check against 1.1.** Every "unchanged" row must be a row of 1.1's inventory, and every "added" row must be absent from it. The check is the reason the ledger is trustworthy: it is tied to the functional's census and not to a general impression.

**The check against §3.** Every "added" row must appear in §3's constructions, and every one does: the state space in 3.4–3.7, the operators in 3.1–3.3, the vacuum in 3.4, the particles in 3.6–3.7. The check is the ledger's internal consistency.

**The absences' persistence.** The nine absences of 1.1 are unchanged, and the ledger's "non-additions" table is where the persistence is recorded. A reader who expects the promotion to produce a second species will find the row's "unchanged" entry and the absence's explanation in 1.1.

**The ceiling's statement.** The $U(1)$ is unchanged because the centre is one-dimensional, and the ceiling is the ledger's sharpest entry. The entry's proof is 2.5's obstruction argument's companion, and the two together are the ledger's structural content.

**The honest sentence.** "The promotion changes what the fields are and not what they are of." The sentence is the ledger's summary, and its two halves are the two tables.

## The Reader's Objections

**"Isn't the state space the biggest addition of all?"** Yes, and it is the first row. The addition is real and it is not a parameter, a field or a symmetry, and the ledger's point is the *kind* of addition.

**"Why is the S-matrix an addition and not a structure?"** Because a classical theory has no matrix elements between asymptotic states. The S-matrix is the promotion's, and its unitarity is a consequence of the algebra's positivity.

**"Does the ledger deny that the theory is quantum?"** No. It says precisely which parts are the quantisation's and which are the functional's. A theory can be quantum and have a small quantum addition, and the model's addition is small in the ledger's sense and decisive in the physics.

**"Why does the ledger matter to a reader who wants predictions?"** Because the predictions' status depends on the ledger. A prediction that uses an imported structure is a prediction of standard quantum field theory applied to this functional; a prediction that uses a native structure is the framework's. The ledger tells the reader which is which.

**"Is the ledger's smallness a weakness?"** It is the model's scope. A framework that claimed a native bosonic ladder would be claiming more, and 2.5's obstruction shows the claim would be false. The ledger's smallness is its honesty.

## What Both Sides Get Wrong

**The overclaim.** "The algebra derives quantum field theory." It does not: the ladders, the promotion rule and the renormalisation programme are imported, and the ledger's right-hand column is the refutation.

**The underclaim.** "The algebra is just a notation for spinors." It is not: the module, the vacuum, the central imaginary unit and the one fermionic mode are the algebra's, and no notation supplies a vacuum.

**The middle claim.** "The algebra supplies the carrier structure and one mode; the rest is standard." That sentence is checkable, and every row of the ledger is a check.

**Why the middle claim is uncomfortable.** Because it is neither a triumph nor a dismissal. A framework whose content is "the module and one mode" is a real contribution and not a theory of everything, and readers on both sides prefer the extremes.

**What would settle it.** A prediction that uses only native structure and is confirmed. The one native mode is too small to give one; a larger native structure would, and 2.5 shows there is none within the algebra's Hermitian sector.

**The reader's discipline.** When a claim is made, ask which column of the ledger it lives in. The question is answerable, and the answer is usually decisive.

## Summary

Quantisation adds a state space, operators, a vacuum, particles, observables and an $S$-matrix; it adds no parameter, no field, no symmetry and no Standard Model. The algebra supplies the module, the vacuum and the centre's imaginary unit, withholds a bosonic ladder by an explicit obstruction, and supplies exactly one native fermionic mode. The internal group is bounded by the centre's dimension. The ledger refutes both the overclaim and the underclaim.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}_\Psi$ | the Hermitian sector of the algebra |
| $\tilde Q_1,\tilde Q_2$ | a would-be oscillator pair, no solution in $\mathbb{B}_\Psi$ |
| $e_t$ | the algebra's time unit, central |
| $a,a^{\dagger}$ | the ladder operators |
| $U(1)$ | the centre's phase group, the symmetry ceiling |

## Further Reading

- *Native and Imported: What the Algebra Supplies per Carrier*, the per-carrier version of this ledger.
- *The Biquaternion Vacuum as a Minimal Idempotent*, the native vacuum.
- *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, the imported ladder.
- *The Promotion: One Substitution, Two Statistics*, the step this article accounts for.
